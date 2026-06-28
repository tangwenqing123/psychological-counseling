"""认证 API"""
from fastapi import APIRouter
from pydantic import BaseModel
router = APIRouter()

@router.post("/login", summary="微信一键登录")
async def login(code: str):
    return {"user_id": "u1", "nickname": "用户", "token": "mock_token"}
