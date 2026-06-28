"""AI心理测评工具 — 后端入口"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, scales, dialogue, reports, admin

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield

app = FastAPI(title="AI心理测评工具", version="1.0.0", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True,
                   allow_methods=["*"], allow_headers=["*"])

app.include_router(auth.router, prefix="/api/auth", tags=["认证"])
app.include_router(scales.router, prefix="/api/scales", tags=["量表"])
app.include_router(dialogue.router, prefix="/api/dialogue", tags=["对话测评"])
app.include_router(reports.router, prefix="/api/reports", tags=["报告"])
app.include_router(admin.router, prefix="/api/admin", tags=["管理后台"])

@app.get("/health")
async def health():
    return {"status": "ok"}
