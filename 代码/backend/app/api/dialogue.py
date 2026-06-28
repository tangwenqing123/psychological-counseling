"""对话测评 API — AI引导式心理评估"""

import uuid
import json
import logging
from typing import Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.core.dialogue_engine import DialogueEngine
from app.core.scales_data import SCALES as SCALES_DATA
from app.core.scale_engine import ScaleEngine

logger = logging.getLogger(__name__)
router = APIRouter()
dialogue_engine = DialogueEngine()

# 会话存储 (生产环境用Redis)
sessions: dict[str, dict] = {}


class DialogueRequest(BaseModel):
    session_id: Optional[str] = None
    message: str

class DialogueResponse(BaseModel):
    session_id: str
    reply: str
    stage: str
    stage_name: str
    completed: bool = False
    recommended_scale: Optional[str] = None
    result: Optional[dict] = None


@router.post("/chat", summary="对话测评")
async def dialogue_chat(data: DialogueRequest):
    """
    AI心理对话测评
    
    流程:
    1. 用户发送消息
    2. AI根据当前阶段回应
    3. 阶段自动推进: 开场→评估→推荐→总结
    4. 评估完成后推荐针对性量表
    """
    session_id = data.session_id or str(uuid.uuid4())

    # 获取或创建会话
    if session_id not in sessions:
        sessions[session_id] = {
            "id": session_id,
            "stage": "greeting",
            "context": {"user_responses": [], "assessed_dimensions": []},
            "message_count": 0,
        }

    session = sessions[session_id]
    session["message_count"] += 1
    session["context"]["user_responses"].append(data.message)

    # 根据当前阶段处理
    stage = session["stage"]
    stage_info = DialogueEngine.STAGES.get(stage)

    # 检查是否可以进入下一阶段
    if session["message_count"] >= stage_info.get("min_turns", 2) * 2:
        next_stage = stage_info.get("next")
        if next_stage:
            session["stage"] = next_stage
            stage = next_stage

    # 评估对话中自动识别维度
    if stage == "assessing":
        for dim in DialogueEngine.ASSESSMENT_DIMENSIONS:
            if dim["id"] not in session["context"]["assessed_dimensions"]:
                for q in dim["questions"]:
                    if any(kw in data.message for kw in ["最近", "感觉", "觉得", "有点", "比较"]):
                        session["context"]["assessed_dimensions"].append(dim["id"])
                        break

    # 生成AI回复
    reply = _generate_reply(session, data.message)

    result = None
    recommended_scale = None

    # 总结阶段：生成评估结果
    if stage == "concluding":
        recommended_scale = dialogue_engine.recommend_scale(session["context"])
        summary = dialogue_engine.generate_summary(session["context"])
        result = {
            "summary": summary,
            "recommended_scale": recommended_scale,
            "assessed_dimensions": session["context"]["assessed_dimensions"],
        }
        session["status"] = "completed"

    return DialogueResponse(
        session_id=session_id,
        reply=reply,
        stage=session["stage"],
        stage_name=stage_info["name"],
        completed=session["stage"] == "concluding",
        recommended_scale=recommended_scale,
        result=result,
    )


@router.get("/sessions/{session_id}", summary="获取对话记录")
async def get_session(session_id: str):
    """获取对话测评会话记录"""
    session = sessions.get(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="会话不存在")
    return session


def _generate_reply(session: dict, user_message: str) -> str:
    """生成AI回复（当前使用模板，接入LLM后替换）"""
    stage = session["stage"]
    count = session["message_count"]

    replies = {
        "greeting": [
            "你好呀！我是你的AI心理助手。很高兴和你聊天~ 😊\n\n今天感觉怎么样？有什么想跟我分享的吗？",
            "嗯，谢谢你的信任。可以再多跟我说说吗？比如最近的生活、工作或者心情怎么样？",
            "我明白。这些感受都是很正常的。每个人都会有状态起伏的时候。",
        ],
        "assessing": [
            f"你提到了很重要的一点。我们来聊聊这个方面——",
            "我理解了。这种感觉持续多久了？",
            "谢谢你愿意分享这些。这些问题通常不容易开口说。",
            "听起来这对你有一些影响。可以具体说说吗？",
            "嗯，这种情况确实会让人感到困扰。你平时是怎么应对的呢？",
        ],
        "recommending": [
            "通过刚才的交流，我对你的情况有了一些了解。",
            "如果方便的话，我建议你可以做一个简短的心理量表，这样可以更准确地了解自己的状态。",
            "别担心，这不是考试。只是帮助你更好地了解自己。量表只有7道题，2分钟就能完成。",
            "你觉得怎么样？要不要试试看？",
        ],
        "concluding": [
            "感谢你今天的分享和信任 🙏\n\n基于我们的对话，我觉得你是一个对自己状态很敏感、愿意面对问题的人，这本身就非常了不起。",
            "根据我们的交流，我整理了一些初步的想法和建议。当然，这不能替代专业诊断。",
            "如果后续有任何需要，随时可以回来找我聊天。照顾好自己~ 🌟",
        ],
    }

    stage_replies = replies.get(stage, replies["greeting"])
    idx = min(count - 1, len(stage_replies) - 1)
    return stage_replies[idx]
