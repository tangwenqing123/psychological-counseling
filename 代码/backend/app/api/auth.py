"""认证 API"""
from fastapi import APIRouter
router = APIRouter()

@router.post("/login", summary="微信登录")
async def login(code: str):
    return {"user_id": "u1", "nickname": "用户", "token": "mock_token"}
