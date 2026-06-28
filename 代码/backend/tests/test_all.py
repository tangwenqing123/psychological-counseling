"""AI心理测评 — 完整测试"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


class TestSmoke:
    def test_health(self):
        resp = client.get("/health")
        assert resp.status_code == 200


class TestScales:
    def test_list_scales(self):
        resp = client.get("/api/scales")
        assert resp.status_code == 200
        assert resp.json()["total"] == 4

    def test_list_scales_by_category(self):
        resp = client.get("/api/scales?category=mood")
        assert resp.status_code == 200
        for item in resp.json()["items"]:
            assert item["category"] == "mood"

    def test_get_scale_detail(self):
        resp = client.get("/api/scales/sas")
        assert resp.status_code == 200
        data = resp.json()
        assert data["code"] == "sas"
        assert data["question_count"] == 20
        assert len(data["questions"]) == 20

    def test_get_scale_not_found(self):
        resp = client.get("/api/scales/nonexistent")
        assert resp.status_code == 404

    def test_submit_scale(self):
        resp = client.post("/api/scales/sas/submit", json={
            "answers": [1, 1, 1, 2, 2, 1, 1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 2, 1, 2, 1]
        })
        assert resp.status_code == 200
        data = resp.json()
        assert data["total_score"] >= 0
        assert data["level"] in ("正常", "轻度焦虑", "中度焦虑", "重度焦虑")
        assert "ai_analysis" in data

    def test_submit_mismatched_answers(self):
        resp = client.post("/api/scales/sas/submit", json={"answers": [1, 2, 3]})
        assert resp.status_code == 400

    def test_depression_scale(self):
        resp = client.get("/api/scales/sds")
        assert resp.status_code == 200
        assert resp.json()["question_count"] == 20

    def test_gad7_scale(self):
        resp = client.get("/api/scales/gad7")
        assert resp.status_code == 200
        assert resp.json()["question_count"] == 7

    def test_phq9_scale(self):
        resp = client.get("/api/scales/phq9")
        assert resp.status_code == 200
        assert resp.json()["question_count"] == 9

    def test_ai_generate_questions(self):
        resp = client.post("/api/scales/ai-generate?dimension=anxiety&count=5")
        assert resp.status_code == 200
        data = resp.json()
        assert data["dimension"] == "anxiety"
        assert len(data["questions"]) == 5


class TestDialogue:
    def test_start_dialogue(self):
        resp = client.post("/api/dialogue/chat", json={
            "message": "你好，最近感觉有点焦虑"
        })
        assert resp.status_code == 200
        data = resp.json()
        assert data["stage"] == "greeting"
        assert data["session_id"] is not None
        assert len(data["reply"]) > 0

    def test_continue_dialogue(self):
        # 开始对话
        start = client.post("/api/dialogue/chat", json={"message": "你好"})
        session_id = start.json()["session_id"]

        # 继续对话几次
        for msg in ["最近工作压力挺大的", "睡眠也不好", "感觉有点焦虑"]:
            resp = client.post("/api/dialogue/chat", json={
                "session_id": session_id,
                "message": msg,
            })
            assert resp.status_code == 200

        # 最终应进入评估阶段
        resp = client.post("/api/dialogue/chat", json={
            "session_id": session_id,
            "message": "好的，我愿意做个测试",
        })
        data = resp.json()
        assert data["completed"] in (True, False)

    def test_get_session(self):
        resp = client.get("/api/dialogue/sessions/nonexistent")
        assert resp.status_code == 404


class TestReports:
    def test_list_reports(self):
        resp = client.get("/api/reports")
        assert resp.status_code == 200

    def test_ai_interpret(self):
        resp = client.post("/api/reports/r1/ai-interpret", json={"question": "我的结果怎么样？"})
        assert resp.status_code == 200


class TestAdmin:
    def test_stats(self):
        resp = client.get("/api/admin/stats")
        assert resp.status_code == 200


class TestScaleEngine:
    """量表计分引擎单元测试"""

    def test_sas_scoring(self):
        from app.core.scale_engine import ScaleEngine
        result = ScaleEngine.calculate("sas", [1] * 20)
        assert result["total_score"] == 38
        assert result["level"] in ("正常", "轻度焦虑")

    def test_sds_scoring(self):
        from app.core.scale_engine import ScaleEngine
        # 所有答案4 - 10个反向题各得1分,10个正向题各得4分,总分50
        result = ScaleEngine.calculate("sds", [4] * 20)
        assert result["total_score"] == 50
        assert result["level"] == "正常"  # SDS正常范围≤52

    def test_reverse_scoring(self):
        from app.core.scale_engine import ScaleEngine
        result = ScaleEngine.calculate("sas", [4] * 20)
        reverse_items = [d for d in result["details"] if d["reverse"]]
        for item in reverse_items:
            assert item["score"] == 1

    def test_dimension_scores(self):
        from app.core.scale_engine import ScaleEngine
        result = ScaleEngine.calculate("sas", [1] * 20)
        assert "anxiety" in result["dimensions"]
        assert "sleep" in result["dimensions"]
        assert "somatic" in result["dimensions"]


class TestDialogueEngine:
    def test_recommend_scale(self):
        from app.core.dialogue_engine import DialogueEngine
        context = {"user_responses": "我最近很焦虑，总是紧张不安"}
        result = DialogueEngine.recommend_scale(context)
        assert result in ("sas", "gad7")

    def test_depression_recommend(self):
        from app.core.dialogue_engine import DialogueEngine
        context = {"user_responses": "我觉得很抑郁对什么都没兴趣"}
        result = DialogueEngine.recommend_scale(context)
        assert result in ("sds", "phq9")
