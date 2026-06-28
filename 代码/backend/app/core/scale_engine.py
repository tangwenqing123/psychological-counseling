"""量表计分引擎"""

from app.core.scales_data import SCALES, SCALE_OPTIONS


class ScaleEngine:
    """量表计分引擎"""

    @staticmethod
    def calculate(scale_code: str, answers: list[int]) -> dict:
        """
        计算量表得分
        
        参数:
            scale_code: 量表代码 (sas/sds/gad7/phq9)
            answers: 答案列表 [1,2,3,...]
        
        返回:
            {"total_score": int, "level": str, "dimensions": {...}, "details": [...]}
        """
        scale = SCALES.get(scale_code)
        if not scale:
            raise ValueError(f"未知量表: {scale_code}")

        questions = scale["questions"]
        if len(answers) != len(questions):
            raise ValueError(f"答案数量({len(answers)})与题目数({len(questions)})不匹配")

        # 逐题计分
        details = []
        dimension_scores = {}
        total = 0

        for q, a in zip(questions, answers):
            is_reverse = q.get("reverse", False)
            # SAS/SDS 使用1-4分制，需要转换反向计分
            if scale["score_type"] == "sum":
                if is_reverse:
                    score = 5 - a  # 1→4, 2→3, 3→2, 4→1
                else:
                    score = a
            else:
                score = a

            dim = q.get("dimension", "general")
            dimension_scores[dim] = dimension_scores.get(dim, 0) + score
            total += score

            details.append({
                "order": q["order"],
                "text": q["text"],
                "answer": a,
                "score": score,
                "reverse": is_reverse,
                "dimension": dim,
            })

        # 根据总分确定等级
        levels = scale["levels"]
        level = "未知"
        for lv in levels:
            if total <= lv["max"]:
                level = lv["label"]
                break

        # 标准化维度得分 (0-100)
        max_score = len(questions) * 4
        normalized_score = round(total / max_score * 100)

        return {
            "total_score": total,
            "normalized_score": normalized_score,
            "level": level,
            "dimensions": dimension_scores,
            "details": details,
        }

    @staticmethod
    def generate_ai_prompt(scale_code: str, result: dict) -> str:
        """生成AI分析提示词"""
        scale = SCALES.get(scale_code, {})
        return f"""你是一位有10年经验的心理咨询师。请根据以下心理测评结果，给用户写一份温暖、专业、有建设性的分析报告。

量表：{scale.get('name', scale_code)}
总分：{result['total_score']}分
评估等级：{result['level']}

请包含以下内容：
1. **结果概述**：用温暖的语言告诉用户测评结果
2. **详细分析**：对各个维度的得分进行解读
3. **生活建议**：给出具体、可操作的建议（饮食、运动、社交、作息等）
4. **专业提醒**：如果结果异常，建议寻求专业帮助

注意：语气要温和、共情、不评判。避免任何可能引起焦虑的表述。"""
