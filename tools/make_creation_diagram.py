#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""產生 OneStack Team Skill 誕生與調校關鍵歷程圖解 (fig5-creation-process.png)。"""
import os
import re
from PIL import Image, ImageDraw, ImageFont

FONT_DIR = r"C:\Windows\Fonts"
OUT_PATH = os.path.normpath(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "images", "fig5-creation-process.png")
)

BG = (247, 249, 252)
INK = (31, 41, 55)
MUTED = (100, 116, 139)
LINE = (203, 213, 225)
WHITE = (255, 255, 255)

PALETTE = [
    (37, 99, 235),   # Blue
    (13, 148, 136),  # Teal
    (124, 58, 237),  # Violet
    (217, 119, 6),   # Amber
    (22, 163, 74),   # Green
]

_font_cache = {}


def F(size, bold=False):
    key = (size, bold)
    if key not in _font_cache:
        name = "msjhbd.ttc" if bold else "msjh.ttc"
        path = os.path.join(FONT_DIR, name)
        if not os.path.exists(path):
            path = os.path.join(FONT_DIR, "msyh.ttc")
        _font_cache[key] = ImageFont.truetype(path, size)
    return _font_cache[key]


def tw(d, t, f):
    return d.textlength(t, font=f)


def wrap(d, text, f, max_w):
    lines, cur = [], ""
    closing = "。，、；：！？）」』】〉…—·%」"
    tokens = re.findall(r"[A-Za-z0-9_./:\-\[\]()%><+=*#]+|\s+|.", text)
    for tok in tokens:
        trial = cur + tok
        if tw(d, trial, f) <= max_w or not cur:
            cur = trial
            continue
        if tok and tok[0] in closing:
            cur = trial
            continue
        lines.append(cur.rstrip())
        cur = tok.lstrip() if tok.strip() else ""
    if cur.strip():
        lines.append(cur.rstrip())
    return lines or [""]


def draw_diagram():
    W, H = 1600, 980
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Header
    d.text((64, 42), "OneStack Team Skill：從零到一的產生與調校關鍵歷程", font=F(36, True), fill=INK)
    d.text(
        (64, 94),
        "在本對話中歷經「盤點 → 整併 → 重構 → 保護 → 沉澱」五大階段，實踐一人公司協同與狀態落地原則",
        font=F(20),
        fill=MUTED,
    )
    d.line([(64, 134), (W - 64, 134)], fill=LINE, width=2)

    stages = [
        {
            "num": "01",
            "title": "現況盤點與資產探索",
            "tag": "Discovery & Audit",
            "bullets": [
                "檢視原始 onestack-team/SKILL.md（158 行基礎協調規範）",
                "比對全域設定與 OneStack-說明 專案（發現 8 張圖與 Word 工具）",
                "確認 GitHub 帳號 vincentchiou 尚未建立 onestack-team 倉庫",
            ],
            "out": "產出：完整資源盤點清單與整合藍圖",
        },
        {
            "num": "02",
            "title": "結構化打包與圖文匯入",
            "tag": "Packaging & Assets",
            "bullets": [
                "建立標準目錄：images/、docs/、tools/",
                "匯入全景架構海報、五階段循環圖、技能地圖與四條守則圖",
                "整合 make_diagrams.py（繪圖）與 md2docx.py（自動排版）",
            ],
            "out": "產出：標準化 Skill 套件資料夾結構",
        },
        {
            "num": "03",
            "title": "核心規格重構與雙向同步",
            "tag": "Skill Upgrade & Sync",
            "bullets": [
                "重構 SKILL.md：融入一人公司（OPC）定位與多 Agent 槓桿思維",
                "明確定義 8 大專業角色路由、5 階段閉環流程與 STATE.md 骨架",
                "同步寫入本機全域目錄 .gemini/config/skills/onestack-team/",
            ],
            "out": "產出：新版 SKILL.md（8,956 bytes）雙地同步",
        },
        {
            "num": "04",
            "title": "旗艦說明主頁與斷點保護",
            "tag": "Docs & Checkpoint",
            "bullets": [
                "撰寫圖文並茂 README.md（含架構圖、角色矩陣表、安裝咒語）",
                "面對對話過濾與額度限制，即時建立 CHECKPOINT.md 斷點記憶",
                "落實「狀態不落地等於沒做」鐵律，確保跨天無縫接續",
            ],
            "out": "產出：README.md（9,924 bytes）+ CHECKPOINT.md",
        },
        {
            "num": "05",
            "title": "歷程沉澱與圖文手冊交付",
            "tag": "Retro & Delivery",
            "bullets": [
                "繪製本流程圖解（fig5-creation-process.png）完整視覺化復盤",
                "編纂從頭到尾產生與調校關鍵過程指南，並自動轉出 DOCX",
                "完成專案級交付文件，隨時可接續 git + gh 一鍵公開發布",
            ],
            "out": "產出：圖文並茂 DOCX 完整歷程紀錄檔",
        },
    ]

    start_y = 165
    card_h = 136
    gap = 20
    left_x = 64
    card_w = W - 128

    for idx, st in enumerate(stages):
        col = PALETTE[idx]
        y0 = start_y + idx * (card_h + gap)
        y1 = y0 + card_h

        # Card shadow + body
        d.rounded_rectangle([left_x + 4, y0 + 4, left_x + card_w + 4, y1 + 4], radius=14, fill=(226, 232, 240))
        d.rounded_rectangle([left_x, y0, left_x + card_w, y1], radius=14, fill=WHITE, outline=LINE, width=2)

        # Left color badge
        badge_w = 110
        d.rounded_rectangle(
            [left_x, y0, left_x + badge_w, y1],
            radius=14,
            fill=col,
            corners=(True, False, False, True),
        )
        num_f = F(40, True)
        nw = tw(d, st["num"], num_f)
        d.text((left_x + (badge_w - nw) / 2, y0 + 32), st["num"], font=num_f, fill=WHITE)
        stage_lbl = "STAGE"
        sf = F(14, True)
        sw = tw(d, stage_lbl, sf)
        d.text((left_x + (badge_w - sw) / 2, y0 + 86), stage_lbl, font=sf, fill=(226, 232, 240))

        # Title + Tag
        tx = left_x + badge_w + 28
        d.text((tx, y0 + 16), st["title"], font=F(24, True), fill=INK)

        tag_f = F(15, True)
        tag_w = tw(d, st["tag"], tag_f) + 24
        title_w = tw(d, st["title"], F(24, True))
        tag_x = tx + title_w + 18
        d.rounded_rectangle([tag_x, y0 + 18, tag_x + tag_w, y0 + 46], radius=8, fill=(241, 245, 249), outline=col, width=1)
        d.text((tag_x + 12, y0 + 22), st["tag"], font=tag_f, fill=col)

        # Bullets
        by = y0 + 54
        bf = F(17)
        for b in st["bullets"]:
            d.ellipse([tx + 2, by + 9, tx + 9, by + 16], fill=col)
            d.text((tx + 20, by), b, font=bf, fill=INK)
            by += 25

        # Output pill on right
        out_f = F(16, True)
        out_w = tw(d, st["out"], out_f) + 28
        ox1 = left_x + card_w - 22
        ox0 = ox1 - out_w
        d.rounded_rectangle([ox0, y0 + 18, ox1, y0 + 50], radius=10, fill=(248, 250, 252), outline=LINE, width=1)
        d.text((ox0 + 14, y0 + 24), st["out"], font=out_f, fill=col)

        # Downward connector arrow between cards
        if idx < len(stages) - 1:
            ax = left_x + badge_w // 2
            ay0 = y1 + 2
            ay1 = y1 + gap - 2
            d.line([(ax, ay0), (ax, ay1 - 4)], fill=MUTED, width=3)
            d.polygon([(ax - 6, ay1 - 6), (ax + 6, ay1 - 6), (ax, ay1)], fill=MUTED)

    # Footer
    d.text(
        (64, H - 36),
        "OneStack Team (onestack-team) ｜ 生成工具：tools/make_creation_diagram.py",
        font=F(15),
        fill=MUTED,
    )

    img.save(OUT_PATH, "PNG")
    print(f"Saved diagram -> {OUT_PATH} ({os.path.getsize(OUT_PATH):,} bytes)")


if __name__ == "__main__":
    draw_diagram()
