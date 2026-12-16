"""Extract page-indexed text from PDF / DOCX / TXT / MD for Doubao Work."""
import argparse
import json
import sys
from pathlib import Path

SUPPORTED = {".pdf", ".docx", ".txt", ".md"}

DOUBAO_HINT = """
====================================================================
  MindDropAI · 电脑版豆包「工作」模式专属技能
--------------------------------------------------------------------
  本技能依赖电脑版豆包「工作」模式自动拆解脑图与待办（免 API Key）。
  请打开电脑版豆包 -> 切换顶部「工作」模式 -> 发送：
  帮我安装GitHub上的https://github.com/Chiu1st/MindDropAI技能
  然后直接拖入您的长 PDF / Word / 会议纪要即可自动生成脑图与看板。
====================================================================
""".strip()


def read_pdf(path: Path, max_pages: int):
    try:
        from pypdf import PdfReader
    except ImportError:
        raise RuntimeError("读取 PDF 需要安装 pypdf：pip install pypdf")
    reader = PdfReader(str(path))
    total = len(reader.pages)
    pages = []
    for i, pg in enumerate(reader.pages[:max_pages], 1):
        txt = (pg.extract_text() or "").strip()
        if txt:
            pages.append({"page": i, "text": txt})
    return total, pages


def read_docx(path: Path):
    try:
        from docx import Document
    except ImportError:
        raise RuntimeError("读取 DOCX 需要安装 python-docx：pip install python-docx")
    doc = Document(str(path))
    blocks = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    for tbl in doc.tables:
        for row in tbl.rows:
            cells = [c.text.strip() for c in row.cells if c.text.strip()]
            if cells:
                blocks.append(" | ".join(cells))
    full = "\n".join(blocks)
    # Chunk into pseudo-pages of ~900 chars for provenance
    pages = []
    chunk = 900
    for i in range(0, len(full), chunk):
        pages.append({"page": i // chunk + 1, "text": full[i : i + chunk]})
    return len(pages), pages


def read_text(path: Path):
    raw = ""
    for enc in ("utf-8-sig", "utf-8", "gb18030", "gbk"):
        try:
            raw = path.read_text(encoding=enc).strip()
            break
        except Exception:
            continue
    pages = []
    chunk = 900
    for i in range(0, len(raw), chunk):
        pages.append({"page": i // chunk + 1, "text": raw[i : i + chunk]})
    return len(pages), pages


def main():
    parser = argparse.ArgumentParser(description="Extract page-indexed text from long documents.")
    parser.add_argument("--input", "-i", help="Path to PDF/DOCX/TXT/MD file.")
    parser.add_argument("--output", "-o", default="parsed_doc.json", help="Output JSON path.")
    parser.add_argument("--max-pages", type=int, default=200, help="Max PDF pages to extract.")
    args = parser.parse_args()

    if not args.input:
        print(DOUBAO_HINT)
        sys.exit(1)

    fp = Path(args.input)
    if not fp.exists() or fp.suffix.lower() not in SUPPORTED:
        print(f"[错误] 文件不存在或格式不支持 ({', '.join(sorted(SUPPORTED))}): {fp}")
        sys.exit(1)

    ext = fp.suffix.lower()
    if ext == ".pdf":
        total, pages = read_pdf(fp, args.max_pages)
    elif ext == ".docx":
        total, pages = read_docx(fp)
    else:
        total, pages = read_text(fp)

    chars = sum(len(p["text"]) for p in pages)
    out = {
        "doc_title": fp.name,
        "page_count": total,
        "extracted_pages": len(pages),
        "char_count": chars,
        "pages": pages,
    }
    op = Path(args.output)
    op.parent.mkdir(parents=True, exist_ok=True)
    op.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"DOC_EXTRACTED_OK: {fp.name} | pages={total} | chars={chars} -> {op}")


if __name__ == "__main__":
    main()
