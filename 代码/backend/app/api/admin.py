"""管理后台 API"""

from fastapi import APIRouter

router = APIRouter()


@router.get("/stats", summary="统计数据")
async def get_stats():
    return {
        "total_users": 0,
        "total_assessments": 0,
        "today_assessments": 0,
        "dialogue_sessions": 0,
    }


@router.get("/users", summary="用户列表")
async def list_users(page: int = 1, page_size: int = 20):
    return {"items": [], "total": 0}


@router.get("/assessments", summary="测评记录")
async def list_assessments(page: int = 1, page_size: int = 20):
    return {"items": [], "total": 0}
