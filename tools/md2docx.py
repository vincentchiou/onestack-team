#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""OneStack-完整指南.md → OneStack-完整指南.docx

支援本文件用到的 Markdown 子集：
標題 #~######、段落、**粗體**、*斜體*、`行內碼`、``` 程式碼區塊、
GFM 表格、無序/有序清單（一層巢狀）、圖片（含標題）、引用、水平線略過。

用法：python tools\\md2docx.py [輸入.md] [輸出.docx]
"""
import os
import re
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
MD_PATH = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "OneStack-完整指南.md")
DOCX_PATH = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "OneStack-完整指南.docx")
BASE = os.path.dirname(os.path.abspath(MD_PATH))

FONT = "Microsoft JhengHei"
MONO = "Consolas"
INK = (31, 41, 55)
BLUE = (37, 99, 235)
GRAY = (100, 116, 139)
CODE_INK = (160, 40, 60)
CODE_BG = "F1F5F9"
HDR_BG = "E8EEF9"

TOKEN = re.compile(r"(\*\*.+?\*\*|`[^`]+`|\*[^*\n]+\*)")

# ------------------------------------------------------------------ 基礎工具


def _style_rfonts(style, name):
    rpr = style.element.get_or_add_rPr()
    rpr.get_or_add_rFonts().set(qn("w:eastAsia"), name)


def _run_shd(run, fill):
    """run 底色（w:shd 在 rPr 中位於 color/sz 之後，直接 append 合乎順序）。"""
    rpr = run._element.get_or_add_rPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    rpr.append(shd)


def _para_shd(paragraph, fill):
    """段落底色（shd 必須插在 spacing 之前）。"""
    ppr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    spacing = ppr.find(qn("w:spacing"))
    if spacing is not None:
        spacing.addprevious(shd)
    else:
        ppr.append(shd)


def _cell_shd(cell, fill):
    tcpr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcpr.append(shd)


def _mkrun(p, text, size=None, color=None, italic=False, bold=False):
    r = p.add_run(text)
    if size:
        r.font.size = Pt(size)
    if color:
        r.font.color.rgb = RGBColor(*color)
    if italic:
        r.italic = True
    if bold:
        r.bold = True
    return r


def add_inline(p, text, size=None, color=None, italic=False, bold=False):
    """解析 **粗體**、`行內碼`、*斜體*（可巢狀）。"""
    pos = 0
    for m in TOKEN.finditer(text):
        if m.start() > pos:
            _mkrun(p, text[pos:m.start()], size, color, italic, bold)
        tok = m.group(0)
        if tok.startswith("**"):
            add_inline(p, tok[2:-2], size, color, italic, True)
        elif tok.startswith("`"):
            r = _mkrun(p, tok[1:-1], size, CODE_INK, italic, bold)
            r.font.name = MONO
            _run_shd(r, CODE_BG)
        else:
            add_inline(p, tok[1:-1], size, color, True, bold)
        pos = m.end()
    if pos < len(text):
        _mkrun(p, text[pos:], size, color, italic, bold)


def add_caption(doc, text):
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_before = Pt(2)
    cap.paragraph_format.space_after = Pt(12)
    r = cap.add_run(text)
    r.font.size = Pt(9)
    r.italic = True
    r.font.color.rgb = RGBColor(*GRAY)
    return cap


def add_page_number(section):
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    f1 = OxmlElement("w:fldChar")
    f1.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = "PAGE"
    f2 = OxmlElement("w:fldChar")
    f2.set(qn("w:fldCharType"), "end")
    run._r.append(f1)
    run._r.append(it)
    run._r.append(f2)
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(*GRAY)


# ------------------------------------------------------------------ 樣式


def setup_styles(doc):
    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor(*INK)
    _style_rfonts(normal, FONT)
    pf = normal.paragraph_format
    pf.line_spacing = 1.3
    pf.space_after = Pt(6)

    specs = {
        "Heading 1": (24, (15, 23, 42), 18, 10),
        "Heading 2": (16, BLUE, 16, 8),
        "Heading 3": (13, INK, 13, 6),
        "Heading 4": (11.5, INK, 11, 4),
    }
    for name, (sz, col, before, after) in specs.items():
        st = doc.styles[name]
        st.font.name = FONT
        st.font.size = Pt(sz)
        st.font.bold = True
        st.font.color.rgb = RGBColor(*col)
        _style_rfonts(st, FONT)
        st.paragraph_format.space_before = Pt(before)
        st.paragraph_format.space_after = Pt(after)
        st.paragraph_format.keep_with_next = True

    for name in ("List Bullet", "List Bullet 2"):
        st = doc.styles[name]
        st.font.name = FONT
        st.font.size = Pt(10.5)
        st.font.color.rgb = RGBColor(*INK)
        _style_rfonts(st, FONT)
        st.paragraph_format.space_after = Pt(3)
        st.paragraph_format.line_spacing = 1.25

    st = doc.styles["Intense Quote"]
    st.font.name = FONT
    st.font.size = Pt(10.5)
    st.font.bold = False
    st.font.italic = False
    st.font.color.rgb = RGBColor(71, 85, 105)
    _style_rfonts(st, FONT)
    st.paragraph_format.space_before = Pt(6)
    st.paragraph_format.space_after = Pt(10)


# ------------------------------------------------------------------ 區塊


def parse_table(doc, rows_raw):
    rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows_raw]
    header = rows[0]
    has_sep = len(rows) > 1 and all(re.fullmatch(r":?-{3,}:?", c) for c in rows[1])
    data = rows[2:] if has_sep else rows[1:]
    ncol = len(header)
    table = doc.add_table(rows=1 + len(data), cols=ncol)
    table.style = "Table Grid"
    table.autofit = True

    trpr = table.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader")
    th.set(qn("w:val"), "true")
    trpr.append(th)

    for j, htxt in enumerate(header):
        cell = table.rows[0].cells[j]
        _cell_shd(cell, HDR_BG)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(3)
        add_inline(p, htxt, size=10, color=INK, bold=True)

    for ri, row in enumerate(data):
        for j in range(ncol):
            txt = row[j] if j < len(row) else ""
            p = table.rows[ri + 1].cells[j].paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            add_inline(p, txt, size=10)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(4)
    return table


def parse_code(doc, buf):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(6)
    pf.space_after = Pt(10)
    pf.line_spacing = 1.05
    pf.left_indent = Cm(0.3)
    pf.right_indent = Cm(0.3)
    _para_shd(p, "EEF2F7")
    for j, ln in enumerate(buf):
        if j:
            p.add_run().add_break()
        r = p.add_run(ln if ln else " ")
        r.font.name = MONO
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(*INK)


# ------------------------------------------------------------------ 主轉換


def convert(md_path, docx_path):
    with open(md_path, encoding="utf-8") as f:
        lines = f.read().splitlines()

    doc = Document()
    setup_styles(doc)

    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.0)
    sec.top_margin = sec.bottom_margin = Cm(1.8)
    add_page_number(sec)

    doc.core_properties.title = "OneStack 合體開發工作流 — 完整指南"
    doc.core_properties.author = "OneStack"

    stats = {"h": 0, "p": 0, "img": 0, "tbl": 0, "code": 0, "li": 0}
    i, n = 0, len(lines)
    while i < n:
        raw = lines[i]
        s = raw.strip()

        if not s:
            i += 1
            continue

        # 程式碼區塊
        if s.startswith("```"):
            i += 1
            buf = []
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i].rstrip())
                i += 1
            i += 1
            parse_code(doc, buf)
            stats["code"] += 1
            continue

        # 標題
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            h = doc.add_heading("", level=len(m.group(1)))
            add_inline(h, m.group(2))
            stats["h"] += 1
            i += 1
            continue

        # 圖片
        m = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", s)
        if m:
            alt, rel = m.group(1), m.group(2)
            full = os.path.join(BASE, rel.replace("/", os.sep))
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.keep_with_next = True
            p.add_run().add_picture(full, width=Inches(6.4))
            if alt:
                add_caption(doc, alt)
            stats["img"] += 1
            i += 1
            continue

        # 表格
        if s.startswith("|"):
            buf = []
            while i < n and lines[i].strip().startswith("|"):
                buf.append(lines[i].strip())
                i += 1
            parse_table(doc, buf)
            stats["tbl"] += 1
            continue

        # 引用
        if s.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip())
                i += 1
            p = doc.add_paragraph(style="Intense Quote")
            add_inline(p, " ".join(x for x in buf if x))
            stats["p"] += 1
            continue

        # 水平線
        if re.fullmatch(r"-{3,}", s):
            i += 1
            continue

        # 無序清單
        m = re.match(r"^(\s*)[-*]\s+(.*)$", raw)
        if m:
            level = 1 if len(m.group(1)) >= 2 else 0
            p = doc.add_paragraph(style="List Bullet" if level == 0 else "List Bullet 2")
            add_inline(p, m.group(2))
            stats["li"] += 1
            i += 1
            continue

        # 有序清單（保留原文編號）
        m = re.match(r"^(\s*)(\d+)\.\s+(.*)$", raw)
        if m:
            lvl = len(m.group(1)) // 2
            p = doc.add_paragraph()
            pf = p.paragraph_format
            pf.left_indent = Cm(0.9 + 0.7 * lvl)
            pf.first_line_indent = Cm(-0.9)
            pf.space_after = Pt(3)
            pf.line_spacing = 1.25
            r = p.add_run(m.group(2) + ". ")
            r.bold = True
            r.font.color.rgb = RGBColor(*BLUE)
            add_inline(p, m.group(3))
            stats["li"] += 1
            i += 1
            continue

        # 段落
        p = doc.add_paragraph()
        add_inline(p, s)
        stats["p"] += 1
        i += 1

    doc.save(docx_path)
    return stats


if __name__ == "__main__":
    st = convert(MD_PATH, DOCX_PATH)
    size = os.path.getsize(DOCX_PATH)
    print(f"OK -> {DOCX_PATH}")
    print(f"  {size:,} bytes | 標題 {st['h']} | 段落 {st['p']} | 清單 {st['li']}"
          f" | 表格 {st['tbl']} | 圖片 {st['img']} | 程式碼 {st['code']}")
