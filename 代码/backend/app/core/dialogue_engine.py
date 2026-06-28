"""对话测评引擎 — LangGraph对话编排"""

import json
import logging
from typing import AsyncGenerator, Optional

logger = logging.getLogger(__name__)


class DialogueEngine:
    """
    对话测评引擎
    
    对话流程状态机:
    greeting → assessing → recommending → concluding
    
    每个阶段AI有不同角色:
    - greeting: 建立信任，了解基本信息
    - assessing: 按心理维度引导对话，收集评估信息
    - recommending: 根据对话评估推荐针对性量表
    - concluding: 总结对话，生成初步评估
    """

    # 对话阶段定义
    STAGES = {
        "greeting": {
            "name": "开场",
            "system_prompt": "你是一位温暖、专业的心理咨询师。你现在要开始一次心理评估对话。"
                           "先和用户打招呼，介绍自己，用轻松的语气让用户放松。"
                           "询问用户今天想聊什么、最近怎么样。不要直接说'我们来测评'。",
            "next": "assessing",
            "min_turns": 2,
        },
        "assessing": {
            "name": "评估",
            "system_prompt": "你是一位心理咨询师，正在通过自然对话了解用户的心理状态。"
                           "你需要从以下维度进行评估：\n"
                           "1. 情绪状态（焦虑、抑郁、烦躁等）\n"
                           "2. 睡眠质量\n"
                           "3. 人际交往\n"
                           "4. 工作/学习压力\n"
                           "5. 自我评价\n\n"
                           "用自然的对话方式提问，不要像审问。每次聚焦1-2个维度。"
                           "表现出共情和理解。",
            "next": "recommending",
            "min_turns": 6,
        },
        "recommending": {
            "name": "推荐",
            "system_prompt": "根据之前的对话，分析用户最需要哪个量表进行进一步评估。"
                           "向用户解释为什么推荐这个量表，并询问是否愿意完成。"
                           "如果用户同意，生成推荐结果。",
            "next": "concluding",
            "min_turns": 2,
        },
        "concluding": {
            "name": "总结",
            "system_prompt": "总结这次对话中了解到的信息，给用户一个温暖、积极的反馈。"
                           "提供一些初步的建议。"
                           "告诉用户如果后续需要帮助可以随时回来。",
            "next": None,
            "min_turns": 2,
        },
    }

    ASSESSMENT_DIMENSIONS = [
        {"id": "mood", "name": "情绪状态", "questions": [
            "最近整体情绪怎么样？", "有没有觉得特别低落或焦虑的时候？"]},
        {"id": "sleep", "name": "睡眠质量", "questions": [
            "最近睡眠怎么样？", "入睡困难吗？中间容易醒吗？"]},
        {"id": "social", "name": "人际交往", "questions": [
            "最近和身边的人相处如何？", "有没有觉得不想和人交流？"]},
        {"id": "stress", "name": "压力感受", "questions": [
            "最近工作/学习压力大吗？", "有没有觉得不堪重负的时候？"]},
        {"id": "self", "name": "自我评价", "questions": [
            "你最近对自己的评价如何？", "有没有觉得自己不够好的想法？"]},
    ]

    @staticmethod
    def get_stage_prompt(stage: str, context: dict) -> str:
        """获取当前阶段的系统提示词"""
        stage_info = DialogueEngine.STAGES.get(stage, DialogueEngine.STAGES["greeting"])
        base_prompt = stage_info["system_prompt"]

        # 添加上下文信息
        if context.get("user_name"):
            base_prompt += f"\n用户姓名：{context['user_name']}"
        if context.get("assessed_dimensions"):
            base_prompt += f"\n已评估维度：{', '.join(context['assessed_dimensions'])}"
        if context.get("user_responses"):
            base_prompt += f"\n对话历史摘要：{context['user_responses'][-500:]}"

        return base_prompt

    @staticmethod
    def generate_summary(context: dict) -> str:
        """生成对话评估总结"""
        dimensions = context.get("assessed_dimensions", [])
        return f"""本次对话评估共覆盖{len(dimensions)}个维度：{', '.join(dimensions)}。
建议用户完成针对性量表以获得更准确的评估结果。"""

    @staticmethod
    def recommend_scale(context: dict) -> str:
        """根据对话内容推荐量表"""
        keywords = {
            "sas": ["焦虑", "紧张", "不安", "担心", "害怕", "心慌"],
            "sds": ["抑郁", "低落", "没兴趣", "累", "无望", "难过", "没意思"],
            "gad7": ["焦虑", "担忧", "烦躁", "紧张", "不安"],
            "phq9": ["抑郁", "低落", "兴趣", "疲惫", "睡眠", "食欲", "没意思"],
        }

        text = str(context.get("user_responses", ""))
        scores = {}
        for k, v in keywords.items():
            scores[k] = sum(1 for kw in v if kw in text)
        best = max(scores, key=scores.get)
        return best if scores[best] > 0 else "sas"
