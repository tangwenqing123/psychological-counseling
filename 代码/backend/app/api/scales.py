"""量表 API — 预设量表 + AI动态出题"""

import uuid
import random
from typing import Optional
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel

from app.core.scales_data import SCALES as SCALES_DATA, SCALE_OPTIONS
from app.core.scale_engine import ScaleEngine

router = APIRouter()


class ScaleQuestion(BaseModel):
    id: str
    order: int
    text: str
    dimension: str
    options: list[dict]

class ScaleDetail(BaseModel):
    code: str
    name: str
    description: str
    category: str
    question_count: int
    questions: list[ScaleQuestion]

class ScaleSubmit(BaseModel):
    answers: list[int]

class ScaleResult(BaseModel):
    scale_code: str
    scale_name: str
    total_score: int
    normalized_score: int
    level: str
    dimensions: dict
    ai_analysis: str = ""


@router.get("", summary="获取量表列表")
async def list_scales(category: Optional[str] = None):
    """获取所有可用量表，可按分类筛选"""
    items = []
    for code, scale in SCALES_DATA.items():
        if category and scale["category"] != category:
            continue
        items.append({
            "code": code,
            "name": scale["name"],
            "category": scale["category"],
            "description": scale["description"],
            "question_count": len(scale["questions"]),
        })
    return {"items": items, "total": len(items)}


@router.get("/{scale_code}", summary="获取量表详情")
async def get_scale(scale_code: str):
    """获取量表完整内容（含题目和选项）"""
    scale = SCALES_DATA.get(scale_code)
    if not scale:
        raise HTTPException(status_code=404, detail="量表不存在")

    # 确定选项类型
    option_key = "frequency_3" if scale["code"] in ("gad7", "phq9") else "frequency_4"
    options = SCALE_OPTIONS[option_key]

    questions = []
    for q in scale["questions"]:
        questions.append(ScaleQuestion(
            id=f"{scale_code}_{q['order']}",
            order=q["order"],
            text=q["text"],
            dimension=q.get("dimension", "general"),
            options=options,
        ))

    return ScaleDetail(
        code=scale["code"],
        name=scale["name"],
        description=scale["description"],
        category=scale["category"],
        question_count=len(questions),
        questions=questions,
    )


@router.post("/{scale_code}/submit", summary="提交量表答案")
async def submit_scale(scale_code: str, data: ScaleSubmit):
    """提交量表答案，返回评分结果和AI分析"""
    try:
        result = ScaleEngine.calculate(scale_code, data.answers)
        scale = SCALES_DATA.get(scale_code, {})

        return ScaleResult(
            scale_code=scale_code,
            scale_name=scale.get("name", ""),
            total_score=result["total_score"],
            normalized_score=result["normalized_score"],
            level=result["level"],
            dimensions=result["dimensions"],
            ai_analysis=f"根据{scale.get('name', scale_code)}测评，"
                       f"您的得分为{result['total_score']}分，"
                       f"评估等级为「{result['level']}」。\n\n"
                       + _generate_advice(result["level"]),
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/ai-generate", summary="AI动态出题")
async def ai_generate_questions(
    dimension: str = Query(..., description="测评维度"),
    count: int = Query(5, description="题目数量"),
):
    """AI根据指定维度动态生成测评题目"""
    # 基于模板生成
    templates = {
        "mood": [
            "最近一周，你感到情绪低落的频率是？",
            "你是否对以前感兴趣的事情失去了兴趣？",
            "你是否感到未来没有希望？",
            "你是否容易哭泣或感到想哭？",
            "你的情绪是否影响到了日常生活？",
        ],
        "anxiety": [
            "最近一周，你感到紧张或焦虑的频率是？",
            "你是否很难放松下来？",
            "你是否因为担心而难以入睡？",
            "你是否感到心跳加快或呼吸急促？",
            "你是否避免某些场合因为会感到焦虑？",
        ],
        "sleep": [
            "你通常需要多长时间才能入睡？",
            "你是否夜间容易醒来？",
            "你早上醒来是否感到精力充沛？",
            "你是否白天感到困倦？",
            "你的睡眠时间是否规律？",
        ],
        "stress": [
            "你是否感到工作/学习压力过大？",
            "你是否难以应对日常事务？",
            "你是否感到身心俱疲？",
            "你是否因为压力而影响了食欲或睡眠？",
            "你是否觉得需要放松但无法做到？",
        ],
    }

    questions = templates.get(dimension, templates["mood"])[:count]
    options = [
        {"text": "完全没有", "score": 0},
        {"text": "轻度", "score": 1},
        {"text": "中度", "score": 2},
        {"text": "严重", "score": 3},
    ]

    return {
        "dimension": dimension,
        "questions": [
            {"id": f"ai_{dimension}_{i}", "order": i + 1, "text": q, "options": options}
            for i, q in enumerate(questions)
        ],
    }


def _generate_advice(level: str) -> str:
    """根据等级生成建议"""
    advices = {
        "正常": "您的心理状态良好，建议保持规律作息、适量运动和健康社交。",
        "轻度焦虑": "您有轻度焦虑倾向，建议尝试深呼吸、冥想等放松训练。如持续不适，可考虑咨询心理专业人员。",
        "中度焦虑": "您的焦虑程度需要关注，建议寻求专业心理咨询。同时注意规律作息、减少咖啡因摄入。",
        "重度焦虑": "您的情况建议尽快寻求专业心理医生或精神科医生的帮助。不要独自承受。",
        "轻度抑郁": "您有轻度抑郁倾向，建议多与亲友交流、保持运动、参与感兴趣的活动。",
        "中度抑郁": "您的抑郁程度需要关注，建议寻求专业心理咨询。同时保持基本作息和社交。",
        "中重度抑郁": "您的情况建议尽快寻求专业心理医生帮助。请记住，寻求帮助是勇敢的表现。",
        "重度抑郁": "请立即寻求专业心理医生或拨打心理援助热线。您的健康非常重要。",
    }
    return advices.get(level, "建议关注自身心理健康，必要时寻求专业帮助。")
