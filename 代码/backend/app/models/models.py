"""数据模型"""

from sqlalchemy import Column, String, Integer, Float, Boolean, DateTime, Text, ForeignKey, JSON
from sqlalchemy.orm import declarative_base
from datetime import datetime
import uuid

Base = declarative_base()

def gen_id():
    return str(uuid.uuid4())


class User(Base):
    __tablename__ = "users"
    id = Column(String(36), primary_key=True, default=gen_id)
    nickname = Column(String(100))
    avatar_url = Column(String(500))
    created_at = Column(DateTime, default=datetime.utcnow)


class Scale(Base):
    """心理量表"""
    __tablename__ = "scales"
    id = Column(String(36), primary_key=True, default=gen_id)
    name = Column(String(200))            # SDS焦虑自评量表
    code = Column(String(50), unique=True) # sds / sas / gad7 / phq9
    description = Column(Text)
    category = Column(String(50))          # mood / anxiety / sleep / stress
    question_count = Column(Integer)
    score_type = Column(String(20))        # sum / avg
    levels = Column(JSON)                  # 等级划分
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    questions = relationship("Question", back_populates="scale", cascade="all,delete-orphan")


class Question(Base):
    __tablename__ = "questions"
    id = Column(String(36), primary_key=True, default=gen_id)
    scale_id = Column(String(36), ForeignKey("scales.id"))
    order = Column(Integer)
    text = Column(Text)                    # 题目内容
    options = Column(JSON)                 # 选项 [{text, score}]
    reverse_score = Column(Boolean, default=False)  # 反向计分
    dimension = Column(String(50))         # 所属维度
    scale = relationship("Scale", back_populates="questions")


class Assessment(Base):
    """测评记录"""
    __tablename__ = "assessments"
    id = Column(String(36), primary_key=True, default=gen_id)
    user_id = Column(String(36), ForeignKey("users.id"))
    mode = Column(String(20))              # dialogue / questionnaire / hybrid
    status = Column(String(20), default="in_progress")  # in_progress / completed
    scale_id = Column(String(36), ForeignKey("scales.id"), nullable=True)
    answers = Column(JSON)                 # 用户答案
    scores = Column(JSON)                  # 各维度分数
    overall_score = Column(Float)
    level = Column(String(50))            # 正常/轻度/中度/重度
    summary = Column(Text)                 # AI总结
    suggestions = Column(JSON)             # AI建议
    created_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)


class DialogueSession(Base):
    """对话测评会话"""
    __tablename__ = "dialogue_sessions"
    id = Column(String(36), primary_key=True, default=gen_id)
    user_id = Column(String(36), ForeignKey("users.id"))
    status = Column(String(20), default="in_progress")
    stage = Column(String(50), default="greeting")  # greeting / assessing / concluding
    context = Column(JSON, default=dict)    # 对话上下文
    dimensions = Column(JSON)              # 评估维度
    result_id = Column(String(36), ForeignKey("assessments.id"), nullable=True)
    message_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
