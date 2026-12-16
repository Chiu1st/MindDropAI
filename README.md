# MindDropAI · 长 PDF 乐高弹跳交互脑图 + 任务看板

把几十页的长 PDF / DOCX / 会议纪要拖给 **电脑版豆包「工作」模式**，一键拆解成：

- **交互式乐高弹跳思维导图（HTML）**：4 色分支积木化展开，**每个节点精确标注 PDF 页码**，点击即看原文摘录、核心结论与执行建议。
- **全员待办派发看板**：自动抽出「谁 / 什么时候 / 做什么」，按 `待启动 / 进行中 / 已确认` 泳道整齐排列。
- **一键三端导出**：`交互脑图与任务看板.html` + `脑图大纲.md`（直接导入 XMind / 飞书思维笔记）+ `行动待办清单.csv`（Excel 双击直开无乱码）。

## 安装方式（仅需 3 步）

1. 打开 **电脑版豆包**客户端，点击顶部切换到 **「工作」** 模式。
2. 发送以下指令：
   ```text
   帮我安装GitHub上的https://github.com/Chiu1st/MindDropAI技能
   ```
3. 自动安装完成后，把你的长 PDF / Word / 会议纪要拖进对话框，说一句「帮我拆成脑图和待办看板」即可。

> 全程依赖电脑版豆包「工作」模式本地解析与分析，**完全免费、开箱即用、无需配置任何 API Key**。

## 支持格式

- `.pdf`（自动按页提取，保留页码索引）
- `.docx`（自动提取段落与表格）
- `.txt` / `.md`（兼容 UTF-8 / GB18030 / GBK）

## 目录结构

```text
MindDropAI/
├── SKILL.md                    # 豆包工作技能执行说明
├── requirements.txt            # Python 依赖（pypdf, python-docx）
├── scripts/
│   ├── extract_doc.py          # 按页提取 PDF / DOCX / TXT 文本
│   └── build_mind_report.py    # 生成交互 HTML、Markdown 脑图与 Excel CSV
└── templates/
    └── mind_template.html      # 乐高弹跳脑图 + 看板前端模板（零外部依赖）
```

## License

MIT
