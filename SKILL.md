---
name: mind-drop-ai
description: 电脑版豆包「工作」模式专属技能：把几十页的长 PDF / DOCX / 会议纪要 / TXT 拆解成乐高弹跳式动态交互思维导图（每个节点带 PDF 页码溯源）与全员待办派发看板（谁/什么时候/做什么），一键导出交互 HTML、Markdown 脑图（兼容 XMind/飞书）与 Excel 待办 CSV。
---

# MindDropAI · 长 PDF 交互脑图与任务看板生成器

本技能专为 **电脑版豆包「工作」模式** 设计，无需任何第三方 API Key，全部在本地按页提取文档内容并由豆包工作直接拆解结构、溯源页码与提取行动项。

## 适用场景
- 几十页的行业研报、年度规划、PRD、方案评审 PDF/DOCX
- 超长会议纪要 / 语音转写逐字稿 TXT/MD
- 项目经理 / 职场打工人快速整理 **可视化脑图 + 责任人/截止日期待办表**

## 标准执行步骤

1. **按页提取文档文本**
   ```bash
   python scripts/extract_doc.py --input "<用户拖入的 PDF/DOCX/TXT 路径>" --output parsed_doc.json
   ```
   *(若缺少 `pypdf` 或 `python-docx`，先执行 `pip install -r requirements.txt`。)*

2. **豆包工作拆解脑图与行动项（严格页码溯源）**
   - 读取 `parsed_doc.json`，保留真实页码 `[P.XX]`，提炼 **4 个核心一级分支**（每个分支 2–4 个二级节点）及 **所有明确的待办任务**（负责人、截止时间、优先级、来源页码）。
   - 若文档未提及某任务的明确负责人或截止日期，请填写 `"待认领"` / `"待确认"`，**严禁编造**。
   - 输出 `mind_result.json`（UTF-8），遵循如下结构：
     ```json
     {
       "doc_title": "文档名称.pdf",
       "page_count": 82,
       "char_count": 46800,
       "is_demo": false,
       "root": { "label": "核心主题（14字内）", "sub": "82 页 PDF · 4 大核心板块" },
       "branches": [
         {
           "id": "b1",
           "label": "增长目标",
           "color": "indigo",
           "page": "P.05",
           "summary": "一级分支一句话总结",
           "children": [
             {
               "id": "b1_1",
               "label": "拉新目标 +40%",
               "page": "P.08",
               "owner": "陈明",
               "due": "12/25",
               "summary": "节点核心结论",
               "quote": "摘自原文档的真实关键句",
               "advice": "AI 补充执行建议"
             }
           ]
         }
       ],
       "tasks": [
         {
           "id": "T01",
           "title": "上线新人裂变弹窗",
           "owner": "陈明",
           "due": "12/20",
           "priority": "P0",
           "status": "todo",
           "color": "indigo",
           "page": "P.27"
         }
       ]
     }
     ```
   - `color` 仅支持：`indigo` / `emerald` / `amber` / `rose`。`status` 仅支持：`todo`（待启动）/ `doing`（进行中）/ `done`（已确认）。

3. **生成交互脑图 HTML + Markdown 脑图 + Excel 待办表**
   ```bash
   python scripts/build_mind_report.py --input mind_result.json --html 交互脑图与任务看板.html --md 脑图大纲.md --csv 行动待办清单.csv
   ```
   - 如用户仅想先体验效果而未提供文档，可运行 `python scripts/build_mind_report.py --demo`。

4. **交付结果给用户**
   - 返回 `交互脑图与任务看板.html`、`脑图大纲.md`（可直接导入 XMind / 飞书思维笔记 / Typora）、`行动待办清单.csv`（UTF-8-SIG，Excel 双击直开）。
   - 在回复中简明列出：文档页数/字数、4 大主线、**P0 紧急待办 TOP3**。
