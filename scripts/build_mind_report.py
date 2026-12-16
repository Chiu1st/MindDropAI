"""Build MindDropAI interactive HTML mindmap + Kanban, Markdown outline, and Excel CSV."""
import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "templates" / "mind_template.html"

DOUBAO_HINT = """
====================================================================
  MindDropAI · 电脑版豆包「工作」模式专属技能
--------------------------------------------------------------------
  未检测到由豆包工作生成的 mind_result.json 拆解文件。
  请打开电脑版豆包 -> 切换顶部「工作」模式 -> 拖入长 PDF / 会议纪要调用。
  （如需先预览乐高弹跳脑图示例效果，可追加 --demo 参数。）
====================================================================
""".strip()


def make_demo_data() -> dict:
    return {
        "doc_title": "2027 Q1 产品增长与运营规划会议纪要.pdf",
        "page_count": 82,
        "char_count": 46800,
        "is_demo": True,
        "root": {
            "label": "2027 Q1 增长与运营规划",
            "sub": "82 页 PDF · 4 大核心主线",
        },
        "branches": [
            {
                "id": "b1",
                "label": "增长目标",
                "color": "indigo",
                "page": "P.05",
                "summary": "明确 Q1 新增、留存与 VIP 续费三大北极星指标及季度里程碑。",
                "children": [
                    {
                        "id": "b1_1",
                        "label": "拉新目标 +40%",
                        "page": "P.08",
                        "owner": "陈明",
                        "due": "01/31",
                        "summary": "Q1 净增有效注册目标较去年 Q4 提升 40%，主攻自然裂变与短视频。",
                        "quote": "“在付费预算仅增 12% 的前提下，通过邀请有礼把自然流量占比拉升至 55%。”",
                        "advice": "拆分为双周冲刺节点，第 3 周即复盘新人分享率。",
                    },
                    {
                        "id": "b1_2",
                        "label": "次月留存 ≥ 52%",
                        "page": "P.14",
                        "owner": "赵雪",
                        "due": "02/15",
                        "summary": "聚焦新用户前 72 小时核心激活动作，拉升次月留存 6 个百分点。",
                        "quote": "“首日完成 1 次模板导出的用户，次月留存率是未导出用户的 3.4 倍。”",
                        "advice": "把首单导出引导直接前置到注册后的第 1 屏。",
                    },
                    {
                        "id": "b1_3",
                        "label": "VIP 续费 68%",
                        "page": "P.19",
                        "owner": "林悦",
                        "due": "03/10",
                        "summary": "上线到期前 7 天个性化使用价值报告，配合阶梯年卡权益。",
                        "quote": "“向到期用户展示『本年已为你节省 42 小时』后，续费意向提升明显。”",
                        "advice": "优先对高频 Top 30% 老客推送早鸟续费立减。",
                    },
                ],
            },
            {
                "id": "b2",
                "label": "产品迭代",
                "color": "emerald",
                "page": "P.24",
                "summary": "围绕转化漏斗痛点，落地 3 项高 ROI 功能版本迭代。",
                "children": [
                    {
                        "id": "b2_1",
                        "label": "新人裂变弹窗",
                        "page": "P.27",
                        "owner": "陈明",
                        "due": "12/20",
                        "summary": "完成任务后弹出双人领 7 天会员卡片，支持一键生成海报。",
                        "quote": "“避免冷启动硬弹窗，统一改为用户在『导出成功』爽点时刻触发。”",
                        "advice": "同步上线 A/B 文案对照实验，3 天定胜负。",
                    },
                    {
                        "id": "b2_2",
                        "label": "自动化引导漏斗",
                        "page": "P.34",
                        "owner": "苏然",
                        "due": "12/24",
                        "summary": "将原本 6 步复杂新手配置压缩为 2 步傻瓜式引导，内置 3 套示例模板，预计首日激活率提升 18%。",
                        "quote": "“第 3 步配置页流失率高达 41%，必须全部改为可选默认值并支持一键跳过。”",
                        "advice": "灰度放量 20% 观察 48 小时，确认首日导出率无回落再全量。",
                    },
                    {
                        "id": "b2_3",
                        "label": "AI 报告一键导出",
                        "page": "P.43",
                        "owner": "王凯",
                        "due": "12/29",
                        "summary": "支持把分析结论同时导出为交互网页、Markdown 与 Excel 表格。",
                        "quote": "“B 端老板习惯看 Excel，运营习惯直接转发在线链接，必须双轨兼容。”",
                        "advice": "CSV 统一采用 UTF-8-SIG 编码，彻底杜绝中文乱码。",
                    },
                ],
            },
            {
                "id": "b3",
                "label": "投放渠道",
                "color": "amber",
                "page": "P.49",
                "summary": "集中 70% 预算到高转化短视频矩阵与垂类 KOL 实测。",
                "children": [
                    {
                        "id": "b3_1",
                        "label": "抖音短视频矩阵",
                        "page": "P.51",
                        "owner": "林悦",
                        "due": "12/22",
                        "summary": "保持每周 3–4 条强视觉反差实测短视频，评论区置顶教程。",
                        "quote": "“前 3 秒展示数量级视觉反差的条均转发率高出普通口播 4.2 倍。”",
                        "advice": "建立爆款脚本模板库，重点复用高转发钩子。",
                    },
                    {
                        "id": "b3_2",
                        "label": "信息流 ROI ≥ 2.4",
                        "page": "P.58",
                        "owner": "周航",
                        "due": "01/05",
                        "summary": "30 万 Q1 信息流预算实行日级盯盘，ROI 低于 1.8 自动止损。",
                        "quote": "“首批 5 万预算只投自然跑出高完播的素材，严禁盲目空烧。”",
                        "advice": "每周五对齐分人群 CPA，及时淘汰疲软素材。",
                    },
                    {
                        "id": "b3_3",
                        "label": "KOL 联名评测",
                        "page": "P.63",
                        "owner": "许安",
                        "due": "01/12",
                        "summary": "签约 15 位效率工具/职场垂类腰部博主做真实场景对比评测。",
                        "quote": "“腰部垂类博主评论区提问率更高，单客获客成本比头部低 38%。”",
                        "advice": "统一提供专属口令与演示素材包，降低拍摄门槛。",
                    },
                ],
            },
            {
                "id": "b4",
                "label": "风险与合规",
                "color": "rose",
                "page": "P.68",
                "summary": "提前堵住隐私合规、节日高并发算力与夜间客服三大短板。",
                "children": [
                    {
                        "id": "b4_1",
                        "label": "隐私合规补齐",
                        "page": "P.70",
                        "owner": "刘洋",
                        "due": "12/21",
                        "summary": "更新本地数据处理说明与隐私授权弹窗，明确不留存用户原稿。",
                        "quote": "“企业客户最关心的不是功能多炫，而是合同/简历是否离开本机。”",
                        "advice": "在首页显眼位置增加『纯本地解析』信任标识。",
                    },
                    {
                        "id": "b4_2",
                        "label": "大促算力扩容",
                        "page": "P.76",
                        "owner": "吴桐",
                        "due": "12/26",
                        "summary": "跨年与开工周前完成弹性节点 3 倍压测，防止并发排队超时。",
                        "quote": "“预估 1 月首个工作日峰值 QPS 为日常的 4.5 倍。”",
                        "advice": "提前演练降级预案与队列进度提示。",
                    },
                    {
                        "id": "b4_3",
                        "label": "客服排班兜底",
                        "page": "P.81",
                        "owner": "高敏",
                        "due": "12/28",
                        "summary": "补齐 20:00–23:00 晚高峰人工响应，上线常见问题快捷卡。",
                        "quote": "“夜间 3 小时贡献了全天 37% 的高意向付费咨询。”",
                        "advice": "同步沉淀 20 条高频安装排障图文回复。",
                    },
                ],
            },
        ],
        "tasks": [
            {"id": "T01", "title": "上线新人裂变弹窗 A/B", "owner": "陈明", "due": "12/20", "priority": "P0", "status": "todo", "color": "emerald", "page": "P.27"},
            {"id": "T02", "title": "补齐本地隐私授权文案", "owner": "刘洋", "due": "12/21", "priority": "P0", "status": "todo", "color": "rose", "page": "P.70"},
            {"id": "T03", "title": "签约 15 位垂类腰部 KOL", "owner": "许安", "due": "01/12", "priority": "P1", "status": "todo", "color": "amber", "page": "P.63"},
            {"id": "T04", "title": "搭建 VIP 到期价值报告", "owner": "林悦", "due": "03/10", "priority": "P1", "status": "todo", "color": "indigo", "page": "P.19"},
            {"id": "T05", "title": "压缩新手引导至 2 步", "owner": "苏然", "due": "12/24", "priority": "P0", "status": "doing", "color": "emerald", "page": "P.34"},
            {"id": "T06", "title": "核对 30 万信息流 ROI 规则", "owner": "周航", "due": "01/05", "priority": "P0", "status": "doing", "color": "amber", "page": "P.58"},
            {"id": "T07", "title": "开发 MD/Excel 双轨导出", "owner": "王凯", "due": "12/29", "priority": "P1", "status": "doing", "color": "emerald", "page": "P.43"},
            {"id": "T08", "title": "执行跨年 3 倍算力压测", "owner": "吴桐", "due": "12/26", "priority": "P0", "status": "doing", "color": "rose", "page": "P.76"},
            {"id": "T09", "title": "锁定 Q1 拉新 +40% 拆解表", "owner": "陈明", "due": "已确认", "priority": "P0", "status": "done", "color": "indigo", "page": "P.08"},
            {"id": "T10", "title": "发布抖音爆款脚本库 V1", "owner": "林悦", "due": "12/22", "priority": "P1", "status": "done", "color": "amber", "page": "P.51"},
            {"id": "T11", "title": "敲定 72h 留存激活口径", "owner": "赵雪", "due": "已确认", "priority": "P1", "status": "done", "color": "indigo", "page": "P.14"},
            {"id": "T12", "title": "排定晚高峰客服值班表", "owner": "高敏", "due": "12/28", "priority": "P1", "status": "done", "color": "rose", "page": "P.81"},
        ],
    }


def write_markdown(data: dict, md_path: Path):
    md_path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        f"# {data.get('root', {}).get('label', '文档脑图')}",
        f"> 来源：{data.get('doc_title', '')}（{data.get('page_count', 0)} 页 / 约 {data.get('char_count', 0)} 字）",
        "",
    ]
    for b in data.get("branches", []):
        lines.append(f"## {b.get('label', '')} ({b.get('page', '')})")
        if b.get("summary"):
            lines.append(f"- 概要：{b['summary']}")
        for ch in b.get("children", []):
            lines.append(f"### {ch.get('label', '')} ({ch.get('page', '')})")
            lines.append(f"- 结论：{ch.get('summary', '')}")
            if ch.get("quote"):
                lines.append(f"- 原文：{ch['quote']}")
            lines.append(f"- 负责人：{ch.get('owner', '待认领')} ｜ 截止：{ch.get('due', '待确认')}")
        lines.append("")
    lines.append("## 行动待办清单")
    st_map = {"todo": "待启动", "doing": "进行中", "done": "已确认"}
    for t in data.get("tasks", []):
        mark = "x" if t.get("status") == "done" else " "
        lines.append(f"- [{mark}] **[{t.get('priority','')}]** {t.get('title','')} — {t.get('owner','')}（截止：{t.get('due','')}｜{st_map.get(t.get('status',''), '')}｜{t.get('page','')}）")
    md_path.write_text("\n".join(lines), encoding="utf-8")


def write_csv(data: dict, csv_path: Path):
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    st_map = {"todo": "待启动", "doing": "进行中", "done": "已确认"}
    with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["编号", "优先级", "待办事项", "负责人", "截止时间", "当前状态", "来源页码"])
        for t in data.get("tasks", []):
            w.writerow([
                t.get("id", ""),
                t.get("priority", ""),
                t.get("title", ""),
                t.get("owner", ""),
                t.get("due", ""),
                st_map.get(t.get("status", ""), t.get("status", "")),
                t.get("page", ""),
            ])


def main():
    parser = argparse.ArgumentParser(description="Build MindDropAI HTML mindmap, Markdown & CSV.")
    parser.add_argument("--input", "-i", help="Path to mind_result.json from Doubao Work.")
    parser.add_argument("--demo", action="store_true", help="Generate realistic 82-page PDF demo.")
    parser.add_argument("--html", default="交互脑图与任务看板.html", help="Output HTML path.")
    parser.add_argument("--md", default="脑图大纲.md", help="Output Markdown mindmap path.")
    parser.add_argument("--csv", default="行动待办清单.csv", help="Output Excel CSV task path.")
    args = parser.parse_args()

    if args.demo:
        data = make_demo_data()
    elif args.input and Path(args.input).exists():
        data = json.loads(Path(args.input).read_text(encoding="utf-8-sig"))
        data["is_demo"] = False
    else:
        print(DOUBAO_HINT)
        sys.exit(1)

    tpl = TEMPLATE.read_text(encoding="utf-8")
    hp = Path(args.html)
    hp.parent.mkdir(parents=True, exist_ok=True)
    hp.write_text(tpl.replace("__MIND_DATA_JSON__", json.dumps(data, ensure_ascii=False)), encoding="utf-8")

    mp = Path(args.md)
    write_markdown(data, mp)

    cp = Path(args.csv)
    write_csv(data, cp)

    n_nodes = 1 + len(data.get("branches", [])) + sum(len(b.get("children", [])) for b in data.get("branches", []))
    print(f"MIND_OK: pages={data['page_count']} | nodes={n_nodes} | tasks={len(data.get('tasks', []))}")
    print(f"  HTML -> {hp.resolve()}")
    print(f"  MD   -> {mp.resolve()}")
    print(f"  CSV  -> {cp.resolve()}")


if __name__ == "__main__":
    main()
