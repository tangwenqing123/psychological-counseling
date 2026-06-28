"""报告 API — 测评结果展示 + AI分析解读"""

from datetime import datetime
from typing import Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()


class ReportResponse(BaseModel):
    id: str
    user_name: str
    mode: str
    created_at: str
    overall_status: str
    scales: list[dict] = []
    dimensions: dict = {}
    summary: str = ""
    suggestions: list[str] = []


@router.get("", summary="报告列表")
async def list_reports(user_id: Optional[str] = None, page: int = 1, page_size: int = 20):
    """获取测评报告列表"""
    return {
        "items": [],
        "total": 0,
    }


@router.get("/{report_id}", summary="报告详情")
async def get_report(report_id: str):
    """获取详细报告"""
    return ReportResponse(
        id=report_id,
        user_name="用户",
        mode="hybrid",
        created_at=datetime.utcnow().isoformat(),
        overall_status="正常",
        scales=[],
        dimensions={},
        summary="根据测评结果，您的心理状态整体良好",
        suggestions=["保持规律作息", "适量运动", "保持社交活动"],
    )


@router.post("/{report_id}/ai-interpret", summary="AI对话式解读")
async def ai_interpret(report_id: str, question: str = ""):
    """AI像咨询师一样跟用户聊测评结果"""
    return {
        "reply": f"感谢你的提问。关于报告结果，我想告诉你的是..."
    }
