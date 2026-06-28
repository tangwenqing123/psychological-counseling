"""心理量表库 — 标准量表数据"""

SAS = {
    "code": "sas",
    "name": "焦虑自评量表 (SAS)",
    "category": "anxiety",
    "description": "Zung焦虑自评量表，用于评估焦虑主观感受",
    "score_type": "sum",
    "levels": [
        {"max": 49, "label": "正常", "color": "green"},
        {"max": 59, "label": "轻度焦虑", "color": "yellow"},
        {"max": 69, "label": "中度焦虑", "color": "orange"},
        {"max": 100, "label": "重度焦虑", "color": "red"},
    ],
    "questions": [
        {"order": 1, "text": "我觉得比平常容易紧张和着急", "dimension": "anxiety"},
        {"order": 2, "text": "我无缘无故地感到害怕", "dimension": "fear"},
        {"order": 3, "text": "我容易心里烦乱或觉得惊恐", "dimension": "panic"},
        {"order": 4, "text": "我觉得我可能将要发疯", "dimension": "psychotic", "reverse": True},
        {"order": 5, "text": "我觉得一切都很好，也不会发生什么不幸", "dimension": "calm", "reverse": True},
        {"order": 6, "text": "我手脚发抖打颤", "dimension": "somatic"},
        {"order": 7, "text": "我因为头痛、颈痛和背痛而苦恼", "dimension": "somatic"},
        {"order": 8, "text": "我感觉容易衰弱和疲乏", "dimension": "somatic"},
        {"order": 9, "text": "我觉得心平气和，并且容易安静坐着", "dimension": "calm", "reverse": True},
        {"order": 10, "text": "我觉得心跳得很快", "dimension": "somatic"},
        {"order": 11, "text": "我因为一阵阵头晕而苦恼", "dimension": "somatic"},
        {"order": 12, "text": "我有晕倒发作，或觉得要晕倒似的", "dimension": "somatic"},
        {"order": 13, "text": "我吸气呼气都感到很容易", "dimension": "calm", "reverse": True},
        {"order": 14, "text": "我手脚麻木和刺痛", "dimension": "somatic"},
        {"order": 15, "text": "我因为胃痛和消化不良而苦恼", "dimension": "somatic"},
        {"order": 16, "text": "我常常要小便", "dimension": "somatic"},
        {"order": 17, "text": "我的手脚常常是干燥温暖的", "dimension": "calm", "reverse": True},
        {"order": 18, "text": "我脸红发热", "dimension": "somatic"},
        {"order": 19, "text": "我容易入睡并且一夜睡得很好", "dimension": "sleep", "reverse": True},
        {"order": 20, "text": "我做恶梦", "dimension": "sleep"},
    ],
}

SDS = {
    "code": "sds",
    "name": "抑郁自评量表 (SDS)",
    "category": "mood",
    "description": "Zung抑郁自评量表，用于衡量抑郁程度",
    "score_type": "sum",
    "levels": [
        {"max": 52, "label": "正常", "color": "green"},
        {"max": 62, "label": "轻度抑郁", "color": "yellow"},
        {"max": 72, "label": "中度抑郁", "color": "orange"},
        {"max": 100, "label": "重度抑郁", "color": "red"},
    ],
    "questions": [
        {"order": 1, "text": "我觉得闷闷不乐，情绪低沉", "dimension": "mood"},
        {"order": 2, "text": "我觉得一天中早晨最好", "dimension": "rhythm", "reverse": True},
        {"order": 3, "text": "我一阵阵哭出来或觉得想哭", "dimension": "mood"},
        {"order": 4, "text": "我晚上睡眠不好", "dimension": "sleep"},
        {"order": 5, "text": "我吃得跟平常一样多", "dimension": "appetite", "reverse": True},
        {"order": 6, "text": "我与异性密切接触时和以往一样感到愉快", "dimension": "interest", "reverse": True},
        {"order": 7, "text": "我发觉我的体重在下降", "dimension": "somatic"},
        {"order": 8, "text": "我有便秘的苦恼", "dimension": "somatic"},
        {"order": 9, "text": "我心跳比平常快", "dimension": "somatic"},
        {"order": 10, "text": "我无缘无故地感到疲乏", "dimension": "somatic"},
        {"order": 11, "text": "我的头脑跟平常一样清楚", "dimension": "cognition", "reverse": True},
        {"order": 12, "text": "我觉得经常做的事情并没有困难", "dimension": "cognition", "reverse": True},
        {"order": 13, "text": "我觉得不安而平静不下来", "dimension": "anxiety"},
        {"order": 14, "text": "我对将来抱有希望", "dimension": "hopeless", "reverse": True},
        {"order": 15, "text": "我比平常容易生气激动", "dimension": "irritability"},
        {"order": 16, "text": "我觉得做出决定是容易的", "dimension": "cognition", "reverse": True},
        {"order": 17, "text": "我觉得自己是个有用的人，有人需要我", "dimension": "selfworth", "reverse": True},
        {"order": 18, "text": "我的生活过得很有意思", "dimension": "interest", "reverse": True},
        {"order": 19, "text": "我认为如果我死了别人会过得更好", "dimension": "suicide"},
        {"order": 20, "text": "平常感兴趣的事我仍然感兴趣", "dimension": "interest", "reverse": True},
    ],
}

GAD7 = {
    "code": "gad7",
    "name": "广泛性焦虑障碍量表 (GAD-7)",
    "category": "anxiety",
    "description": "广泛性焦虑障碍筛查量表",
    "score_type": "sum",
    "levels": [
        {"max": 4, "label": "正常", "color": "green"},
        {"max": 9, "label": "轻度焦虑", "color": "yellow"},
        {"max": 14, "label": "中度焦虑", "color": "orange"},
        {"max": 21, "label": "重度焦虑", "color": "red"},
    ],
    "questions": [
        {"order": 1, "text": "感到紧张、焦虑或烦躁", "dimension": "anxiety"},
        {"order": 2, "text": "无法停止或控制担忧", "dimension": "worry"},
        {"order": 3, "text": "过分担忧各种事情", "dimension": "worry"},
        {"order": 4, "text": "很难放松下来", "dimension": "tension"},
        {"order": 5, "text": "坐立不安，难以安静坐着", "dimension": "agitation"},
        {"order": 6, "text": "容易烦恼或被激怒", "dimension": "irritability"},
        {"order": 7, "text": "害怕有可怕的事情发生", "dimension": "fear"},
    ],
}

PHQ9 = {
    "code": "phq9",
    "name": "患者健康问卷 (PHQ-9)",
    "category": "mood",
    "description": "抑郁症筛查量表",
    "score_type": "sum",
    "levels": [
        {"max": 4, "label": "正常", "color": "green"},
        {"max": 9, "label": "轻度抑郁", "color": "yellow"},
        {"max": 14, "label": "中度抑郁", "color": "orange"},
        {"max": 19, "label": "中重度抑郁", "color": "red"},
        {"max": 27, "label": "重度抑郁", "color": "darkred"},
    ],
    "questions": [
        {"order": 1, "text": "做事时提不起劲或没有兴趣", "dimension": "interest"},
        {"order": 2, "text": "感到心情低落、沮丧或绝望", "dimension": "mood"},
        {"order": 3, "text": "入睡困难、睡不安稳或睡眠过多", "dimension": "sleep"},
        {"order": 4, "text": "感觉疲倦或没有活力", "dimension": "energy"},
        {"order": 5, "text": "食欲不振或吃太多", "dimension": "appetite"},
        {"order": 6, "text": "觉得自己很糟或很失败", "dimension": "selfworth"},
        {"order": 7, "text": "对事物专注有困难", "dimension": "cognition"},
        {"order": 8, "text": "动作或说话速度缓慢到别人已经觉察", "dimension": "psychomotor"},
        {"order": 9, "text": "有不如死掉或用某种方式伤害自己的念头", "dimension": "suicide"},
    ],
}

SCALES = {s["code"]: s for s in [SAS, SDS, GAD7, PHQ9]}

# 每个量表的选项统一
SCALE_OPTIONS = {
    "frequency_4": [  # SAS/SDS: 没有/有时/经常/总是
        {"text": "没有或很少时间", "score": 1},
        {"text": "少部分时间", "score": 2},
        {"text": "相当多时间", "score": 3},
        {"text": "绝大部分或全部时间", "score": 4},
    ],
    "frequency_3": [  # GAD-7/PHQ-9: 完全不会/几天/一半以上/几乎每天
        {"text": "完全不会", "score": 0},
        {"text": "好几天", "score": 1},
        {"text": "一半以上天数", "score": 2},
        {"text": "几乎每天", "score": 3},
    ],
}
