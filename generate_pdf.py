#!/usr/bin/env python3
"""Generate AI心理测评工具 方案书 PDF — compacted version"""
from fpdf import FPDF
import os

FONT_PATH = "C:/Windows/Fonts/msyh.ttc"
OUTPUT_DIR = "C:/Users/25714/Desktop/项目/心理咨询"


class ProposalPDF(FPDF):
    def __init__(self):
        super().__init__()
        self.add_font("yh", "", FONT_PATH)
        self.add_font("yh", "B", FONT_PATH)

    def header(self):
        if self.page_no() > 1:
            self.set_font("yh", "B", 7)
            self.set_text_color(140, 140, 140)
            self.cell(0, 6, "AI心理测评工具 — 技术方案与报价书", align="C")
            self.ln(6)

    def footer(self):
        if self.page_no() > 1:
            self.set_y(-12)
            self.set_font("yh", "", 7)
            self.set_text_color(160, 160, 160)
            self.cell(0, 8, f"第 {self.page_no()} 页", align="C")

    def cover_page(self):
        self.add_page()
        self.ln(40)
        self.set_font("yh", "B", 26)
        self.set_text_color(30, 60, 114)
        self.cell(0, 12, "AI心理测评工具", align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(3)
        self.set_font("yh", "", 13)
        self.set_text_color(100, 100, 100)
        self.cell(0, 8, "技术方案 · 开发周期 · 报价书", align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(12)
        self.set_draw_color(30, 60, 114)
        self.set_line_width(0.4)
        self.line(50, self.get_y(), 160, self.get_y())
        self.ln(10)
        self.set_font("yh", "", 10)
        self.set_text_color(110, 110, 110)
        self.cell(0, 7, "提交日期：2026年6月12日", align="C", new_x="LMARGIN", new_y="NEXT")
        self.cell(0, 7, "客户：马玲玉（@湾流畅游）", align="C", new_x="LMARGIN", new_y="NEXT")
        self.cell(0, 7, "技术方：御风而行", align="C", new_x="LMARGIN", new_y="NEXT")

    def sec_title(self, num, title):
        """Section title with compact spacing"""
        self.ln(4)
        self.set_font("yh", "B", 14)
        self.set_text_color(30, 60, 114)
        self.cell(0, 8, f"{num}. {title}", new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(30, 60, 114)
        self.set_line_width(0.3)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(3)

    def sub(self, title):
        """Sub-title"""
        self.set_font("yh", "B", 10.5)
        self.set_text_color(50, 50, 50)
        self.ln(2)
        self.cell(0, 6, title, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def txt(self, s):
        """Body text"""
        self.set_font("yh", "", 9.5)
        self.set_text_color(40, 40, 40)
        self.multi_cell(0, 5, s)
        self.ln(1)

    def bul(self, items):
        """Bullet list"""
        self.set_font("yh", "", 9.5)
        self.set_text_color(40, 40, 40)
        for item in items:
            self.cell(4)
            self.multi_cell(0, 5, "  " + item)
            self.ln(0.5)
        self.ln(1)

    def _table_rows(self, headers, rows, col_widths):
        """Draw header + rows with auto height"""
        # Header
        self.set_font("yh", "B", 8.5)
        self.set_fill_color(30, 60, 114)
        self.set_text_color(255, 255, 255)
        x0 = self.get_x()
        y0 = self.get_y()
        for i, h in enumerate(headers):
            self.set_xy(x0 + sum(col_widths[:i]), y0)
            self.cell(col_widths[i], 6, h, border=1, fill=True, align="C")
        self.ln(6)

        # Rows
        self.set_font("yh", "", 8.5)
        alt = False
        for row in rows:
            self.set_text_color(40, 40, 40)
            if alt:
                self.set_fill_color(242, 246, 252)
            else:
                self.set_fill_color(255, 255, 255)

            # Calculate row height
            h = 6
            for i, cell_text in enumerate(row):
                lines = self.multi_cell(col_widths[i], 5, cell_text, dry_run=True, output="LINES")
                needed = len(lines) * 5 + 2
                if needed > h:
                    h = needed

            x1 = self.get_x()
            y1 = self.get_y()
            for i, cell_text in enumerate(row):
                cx = x1 + sum(col_widths[:i])
                self.set_xy(cx, y1)
                self.cell(col_widths[i], h, "", border=1, fill=True)
                self.set_xy(cx + 1, y1 + 1)
                self.multi_cell(col_widths[i] - 2, 5, cell_text)
            self.set_xy(x1, y1 + h)
            alt = not alt
        self.ln(2)

    def tbl(self, headers, rows, col_widths=None):
        """Public table helper"""
        if col_widths is None:
            col_widths = [190 / len(headers)] * len(headers)
        self._table_rows(headers, rows, col_widths)

    def timeline(self, phases):
        """Timeline table: phase | duration | details"""
        self._table_rows(
            ["阶段", "时间", "内容"],
            phases,
            [50, 28, 112],
        )


def build():
    p = ProposalPDF()

    # ============== Cover ==============
    p.cover_page()

    # ============== 1 项目背景 ==============
    p.add_page()
    p.sec_title("一", "项目背景")
    p.txt(
        "本方案基于客户马玲玉的需求，旨在开发一款 AI 心理测评工具。"
        "该工具支持智能体对话和测评问卷两种模式，问卷由预设+智能体生成的混合方式产生，接入 AI 模型需客户提供 API Key。"
    )
    p.txt("以下提供四套完整方案，涵盖不同功能深度和预算等级，供客户选择。")

    # ============== 2 模式矩阵 ==============
    p.sec_title("二", "模式矩阵 — 四大可变维度")
    p.txt("四个核心设计维度，每个维度有多种可选模式。不同组合产生不同方案。")

    p.sub("维度一：交互形式")
    p.tbl(
        ["选项", "说明", "用户体验"],
        [
            ["A1 纯对话", "全程 AI 聊天形式测评", "最佳，像咨询师聊天"],
            ["A2 纯问卷", "传统量表题目，AI 可选做结果解读", "标准化但枯燥"],
            ["A3 对话+问卷混合", "先聊天了解状态→推荐针对性问卷", "最佳，兼顾体验+科学性"],
        ],
        [40, 80, 70],
    )

    p.sub("维度二：问卷生成方式")
    p.tbl(
        ["选项", "说明", "复杂度"],
        [
            ["B1 全预设", "心理量表固定（SAS/SDS 等标准量表）", "★ 最低"],
            ["B2 全AI生成", "每次 AI 根据用户状态实时出题", "★★★ 最高"],
            ["B3 预设+AI混合", "核心量表预设 + AI动态补充题目", "★★ 适中"],
        ],
        [40, 80, 70],
    )

    p.sub("维度三：测评深度")
    p.tbl(
        ["选项", "说明", "适用场景"],
        [
            ["C1 单量表筛查", "针对一个维度（如抑郁/焦虑）出结果", "快速筛查"],
            ["C2 多维度综合", "多个心理维度综合评估，生成雷达图", "全面评估"],
            ["C3 开放式心理画像", "无固定维度，AI自由对话后输出心理画像", "深度探索"],
        ],
        [45, 80, 65],
    )

    p.sub("维度四：结果呈现")
    p.tbl(
        ["选项", "说明"],
        [
            ["D1 简单评分", '分数 + 等级（如"轻度焦虑"）'],
            ["D2 详细报告", "结构化报告：分数+分析+建议"],
            ["D3 对话式解读", "AI 像咨询师一样跟用户聊结果"],
        ],
        [45, 145],
    )

    # ============== 3 方案对比 ==============
    p.add_page()
    p.sec_title("三", "四套方案对比一览")
    p.tbl(
        ["方案", "定位", "周期", "报价", "适合场景"],
        [
            ["A 轻量版", "纯对话式测评", "2~3周", "8K~15K", "预算有限、快速验证"],
            ["B 标准版", "问卷+AI解读", "4~5周", "15K~25K", "需要科学性+信效度"],
            ["C 完整版", "双模式智能测评", "6~8周", "30K~50K", "主推方案，全功能"],
            ["D 企业版", "全功能心理平台", "8~12周", "50K~80K+", "长期运营、多场景"],
        ],
        [30, 45, 30, 35, 50],
    )

    # ============== 4 方案A ==============
    p.add_page()
    p.sec_title("四", "方案A：轻量版 — 智能对话式测评")
    p.sub("方案概述")
    p.txt("纯智能体对话模式，无传统问卷。AI 根据预设测评维度进行引导式对话，对话结束后自动生成评估报告。最简单、最快速的方案，适合快速上线验证市场。")
    p.sub("功能列表")
    p.bul(["AI 对话引导：按心理评估框架自然对话", "多维度评估：情绪、睡眠、交往等基础维度", "自动报告：对话结束 AI 生成评分+建议", "聊天界面：简洁聊天主界面（Web/H5）"])
    p.sub("技术架构")
    p.txt("FastAPI + LangGraph 编排对话流程 | LLM API（客户提供） | MySQL 存储 | 前端简洁聊天页")
    p.sub("开发周期：2~3周")
    p.timeline([
        ["系统设计", "3天", "确定测评维度、对话流程设计"],
        ["对话引擎", "5天", "LangGraph 状态机编排（开场→评估→结论）"],
        ["前端页面", "3天", "聊天界面 + 结果展示"],
        ["报告生成", "2天", "AI 综合分析+建议生成"],
        ["测试+部署", "2天", "联调测试、上线部署"],
    ])
    p.sub("报价参考：8,000 ~ 15,000 元")
    p.txt("包含：系统设计、开发、测试、部署、1个月维护")

    # ============== 5 方案B ==============
    p.add_page()
    p.sec_title("五", "方案B：标准版 — 问卷+AI解读")
    p.sub("方案概述")
    p.txt("传统心理量表为主，AI 生成分析报告并提供对话式结果解读。预置标准心理量表（SDS/SAS/GAD-7/PHQ-9 等），量表评分 + AI 分析 + 对话解读。适合需要科学性和信效度的场景。")
    p.sub("功能列表")
    p.bul(["预置多套标准心理量表（含计分规则和结果解释）", "AI 动态生成补充题目（可选）", "详细报告生成：分数+分析+建议", "对话式结果解读：AI 像咨询师一样聊结果", "管理后台：题库管理、用户管理、结果查看"])
    p.sub("开发周期：4~5周")
    p.timeline([
        ["系统设计", "3天", "数据库设计、接口设计"],
        ["题库系统", "5天", "量表 CRUD + 计分算法 + 结果解释"],
        ["问卷前端", "5天", "题卡+跳转+计时+计分"],
        ["AI报告引擎", "5天", "分析报告 + 对话式解读"],
        ["管理后台", "4天", "题库、用户、结果管理"],
        ["测试+部署", "3天", "联调、UAT、上线"],
    ])
    p.sub("报价参考：15,000 ~ 25,000 元")
    p.txt("包含：系统设计、开发、测试、部署、管理后台、1个月维护")

    # ============== 6 方案C ==============
    p.add_page()
    p.sec_title("六", "方案C：完整版 — 双模式智能测评系统")
    p.sub("方案概述（推荐方案）")
    p.txt("对话 + 问卷双模式并行，用户自由选择入口。预设题库 + AI 动态生成混合。")
    p.txt("对话模式下 AI 先了解用户状态，再推荐针对性问卷；问卷模式下用户直接填写量表，AI 生成分析报告。两种模式的数据汇聚到同一个个人心理档案。")
    p.sub("核心流程")
    p.txt(
        "用户进入 -> 选择模式\n"
        "\n"
        "  1. 智能体对话：AI引导心理聊天，自动评估\n"
        "      -> 对话结束后AI推荐针对性问卷补充\n"
        "\n"
        "  2. 快速测评：直接进入问卷模式\n"
        "      -> 填写->AI分析报告->可与AI聊结果\n"
        "\n"
        "两种模式的数据最终汇聚到同一个个人心理档案"
    )
    p.sub("技术架构")
    p.txt(
        "前端 (Web/H5)\n"
        "  -> FastAPI + LangGraph\n"
        "       - 对话智能体 (LangGraph StateGraph)\n"
        "          - 开场引导节点\n"
        "          - 评估对话节点（按心理维度分支）\n"
        "          - 结论生成节点\n"
        "       - 问卷引擎\n"
        "          - 预置量表库\n"
        "          - AI动态出题模块\n"
        "       - 报告生成引擎\n"
        "          - 评分聚合\n"
        "          - AI分析报告\n"
        "  -> MySQL（题库+用户+结果）\n"
        "  -> LLM API（客户提供 Key）"
    )
    p.sub("开发周期：6~8周")
    p.timeline([
        ["系统设计", "5天", "数据库、接口、对话流程设计"],
        ["对话智能体", "7天", "LangGraph状态机编排，多维度分支逻辑"],
        ["问卷引擎", "7天", "预设量表 + AI动态出题"],
        ["报告系统", "5天", "评分聚合 + AI分析报告 + 对话解读"],
        ["前端", "7天", "双模式入口 + 对话+问卷+报告页"],
        ["管理后台", "5天", "题库管理、用户管理、结果查看"],
        ["联调+测试+部署", "5天", "全流程联调、UAT、上线部署"],
    ])
    p.sub("报价参考：30,000 ~ 50,000 元")
    p.txt("包含：系统设计、开发、测试、部署、管理后台、2个月维护")

    # ============== 7 方案D ==============
    p.add_page()
    p.sec_title("七", "方案D：企业版 — 全功能心理测评平台")
    p.sub("方案概述")
    p.txt("在方案C的基础上扩展为完整平台，适合长期运营、多场景复用。")
    p.sub("增加功能")
    p.bul([
        "微信小程序端（接入微信生态）",
        "多角色权限：管理员/咨询师/用户",
        "多量表配置中心：非技术人员可自行配题",
        "对话历史回溯 + 咨询师介入标记",
        "数据看板：趋势分析、群体分析",
        "API 开放接口：可嵌入第三方系统",
        "测评模板系统：不同场景不同模板",
    ])
    p.sub("开发周期：8~12周")
    p.sub("报价参考：50,000 ~ 80,000+ 元")

    # ============== 8 数据策略 ==============
    p.add_page()
    p.sec_title("八", "数据策略")
    p.txt("开发阶段不依赖客户提供数据，所有开发素材均可从公开渠道解决。")
    p.sub("数据类型与来源")
    p.tbl(
        ["数据类型", "用途", "来源", "风险"],
        [
            ["心理量表（题目+计分）", "核心测评逻辑", "公开学术资源", "低风险"],
            ["对话测试数据", "开发测试", "LLM生成模拟对话", "低风险"],
            ["心理学知识", "AI回答参考", "公开教材/百科", "低风险"],
            ["自定义量表", "客户特定需求", "客户提供", "客户负责"],
            ["真实用户数据", "训练/优化", "不接触，客户负责合规", "高风险，开发不用"],
        ],
        [42, 38, 55, 55],
    )
    p.sub("建议技术路线")
    p.txt("大模型 + 提示词工程 + RAG。不需要微调模型，不需要大量真实训练数据。通过提示词工程设计 AI 的测评行为，通过 RAG 嵌入心理学知识库提升回答质量。这是最快最稳的路线。")

    # ============== 9 合作流程 ==============
    p.add_page()
    p.sec_title("九", "合作流程")
    p.sub("建议合作步骤")
    p.tbl(
        ["阶段", "时间", "交付物"],
        [
            ["1. 确认方案", "1~3天", "确定方案范围、签订合同"],
            ["2. 系统设计", "方案内", "需求文档 / 技术方案文档"],
            ["3. 开发实施", "方案内", "代码、接口文档"],
            ["4. 内部测试", "方案内", "测试报告"],
            ["5. UAT 用户验收", "3~5天", "客户验收签字"],
            ["6. 上线部署", "1~2天", "生产环境上线"],
            ["7. 维护期", "1~2月", "Bug修复、技术支持"],
        ],
    )

    # ============== 10 汇总 ==============
    p.add_page()
    p.sec_title("十", "报价汇总表")
    p.tbl(
        ["方案", "周期", "报价范围", "适合场景"],
        [
            ["A 轻量版", "2~3周", "8K~15K", "预算有限，快速验证"],
            ["B 标准版", "4~5周", "15K~25K", "需要科学性+信效度"],
            ["C 完整版（推荐）", "6~8周", "30K~50K", "对话+问卷双模式"],
            ["D 企业版", "8~12周", "50K~80K+", "长期运营，多场景"],
        ],
        [40, 35, 45, 70],
    )
    p.ln(3)
    p.sub("备注")
    p.bul([
        "以上报价均为参考价，具体根据确定方案后细化",
        "LLM API 调用费用由客户提供的 API Key 自行承担",
        "合同签订后支付 50% 开发款，上线前支付 50% 尾款",
        "维护期后的长期技术支持另议",
    ])

    # Save
    out = os.path.join(OUTPUT_DIR, "AI心理测评工具_技术方案与报价书.pdf")
    p.output(out)
    print(f"OK: {out}")


if __name__ == "__main__":
    build()
