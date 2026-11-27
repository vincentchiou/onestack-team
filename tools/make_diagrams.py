#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""產生 OneStack 說明文件的 4 張圖解（Python + PIL，微軟正黑體）。

輸出到 ../images/：
  fig1-workflow.png  五階段循環工作流
  fig2-skills-map.png 十個技能地圖
  fig3-state.png     STATE.md 跨 session 機制
  fig4-rules.png     四條鐵律
"""
import math
import os
import re

from PIL import Image, ImageDraw, ImageFont

FONT_DIR = r"C:\Windows\Fonts"
OUT_DIR = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "images"))

BG = (247, 249, 252)
INK = (31, 41, 55)
MUTED = (100, 116, 139)
LINE = (203, 213, 225)
WHITE = (255, 255, 255)
BLUE = (37, 99, 235)
VIOLET = (124, 58, 237)
TEAL = (13, 148, 136)
AMBER = (217, 119, 6)
ROSE = (225, 29, 72)
CYAN = (8, 145, 178)
GREEN = (22, 163, 74)
SLATE = (51, 65, 85)
INDIGO = (79, 70, 229)
GREY = (148, 163, 184)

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


def ctext(d, cx, y, t, f, fill):
    d.text((cx - tw(d, t, f) / 2, y), t, font=f, fill=fill)


def _tokens(text):
    return re.findall(r"[A-Za-z0-9_./:\-\[\]()%><+=*#]+|\s+|.", text)


def wrap(d, text, f, max_w):
    """中文逐字、英文依詞換行；收尾標點不斷行（行首禁則）。"""
    lines, cur = [], ""
    closing = "。，、；：！？）」』】〉…—·%」"
    for tok in _tokens(text):
        trial = cur + tok
        if tw(d, trial, f) <= max_w or not cur:
            cur = trial
            continue
        if tok and tok[0] in closing:  # 標點擠在行末，不留孤字
            cur = trial
            continue
        lines.append(cur.rstrip())
        cur = tok.lstrip() if tok.strip() else ""
        while tw(d, cur, f) > max_w and len(cur) > 1:
            cut = len(cur)
            while cut > 1 and tw(d, cur[:cut], f) > max_w:
                cut -= 1
            lines.append(cur[:cut])
            cur = cur[cut:]
    if cur.strip():
        lines.append(cur.rstrip())
    return lines or [""]


def text_block(d, x, y, lines, f, fill, line_h, align="left", box_w=None):
    for i, ln in enumerate(lines):
        if align == "center" and box_w:
            lx = x + (box_w - tw(d, ln, f)) / 2
        else:
            lx = x
        d.text((lx, y + i * line_h), ln, font=f, fill=fill)
    return y + len(lines) * line_h


def rr(d, box, r, fill=None, outline=None, width=1, corners=None):
    kw = dict(fill=fill, outline=outline, width=width)
    if corners:
        kw["corners"] = corners
    try:
        d.rounded_rectangle(box, radius=r, **kw)
    except TypeError:  # 舊版 Pillow 無 corners 參數
        d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def arrow(d, p1, p2, color, width=4, head=15):
    d.line([p1, p2], fill=color, width=width)
    ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
    for da in (math.pi - 0.42, math.pi + 0.42):
        a = ang + da
        d.line([p2, (p2[0] + head * math.cos(a), p2[1] + head * math.sin(a))], fill=color, width=width)


def band_header(d, y, color, text):
    d.rectangle((50, y + 4, 58, y + 36), fill=color)
    d.text((72, y), text, font=F(26, True), fill=color)


def skill_card(d, box, color, tag, name, desc, desc_size=16, name_size=22, band=38):
    x0, y0, x1, y1 = box
    R = 14
    rr(d, box, R, fill=color, outline=color, width=2)
    rr(d, (x0, y0 + band, x1, y1), R, fill=WHITE, outline=LINE, width=2,
       corners=(False, False, True, True))
    ctext(d, (x0 + x1) / 2, y0 + (band - 15) / 2, tag, F(15, True), WHITE)
    ctext(d, (x0 + x1) / 2, y0 + band + 12, name, F(name_size, True), INK)
    f = F(desc_size)
    lines = wrap(d, desc, f, (x1 - x0) - 34)
    text_block(d, x0 + 17, y0 + band + 12 + name_size + 16, lines, f, MUTED, desc_size + 8)


# ---------------------------------------------------------------- cover
def _lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def cover():
    """程序繪製封面：藍→青漸層＋五節點循環＋螢幕元素（無文字）。"""
    W, H = 1800, 760
    top, bottom = (30, 64, 175), (13, 148, 136)
    img = Image.new("RGB", (W, H))
    px = img.load()
    for y in range(H):
        c = _lerp(top, bottom, y / (H - 1))
        for x in range(W):
            px[x, y] = c
    d = ImageDraw.Draw(img, "RGBA")

    # 淡點陣裝飾
    for gy in range(40, H, 56):
        for gx in range(40, W, 56):
            d.ellipse((gx - 2, gy - 2, gx + 2, gy + 2), fill=(255, 255, 255, 26))

    cx, cy, R = W / 2, H / 2 - 6, 258
    phase_colors = [
        (37, 99, 235), (124, 58, 237), (22, 163, 74), (217, 119, 6), (225, 29, 72),
    ]

    # 循環弧線（分段圓弧＋箭頭）
    for k in range(5):
        a0 = -90 + k * 72 - 26
        a1 = -90 + k * 72 + 20
        d.arc((cx - R, cy - R, cx + R, cy + R), a0, a1, fill=(255, 255, 255, 150), width=6)
        # 箭頭（於 a1 處）
        ar = math.radians(a1)
        px_, py_ = cx + R * math.cos(ar), cy + R * math.sin(ar)
        tang = ar + math.pi / 2
        for s in (2.6, -2.6):
            b = tang + s
            d.line([(px_, py_), (px_ + 30 * math.cos(b), py_ + 30 * math.sin(b))],
                   fill=(255, 255, 255, 200), width=6)

    # 五個節點
    for k in range(5):
        ang = math.radians(-90 + k * 72)
        nx, ny = cx + R * math.cos(ang), cy + R * math.sin(ang)
        r = 54
        d.ellipse((nx - r, ny - r, nx + r, ny + r), fill=(255, 255, 255, 245),
                  outline=(255, 255, 255, 255), width=6)
        ic = phase_colors[k]
        d.ellipse((nx - 26, ny - 26, nx + 26, ny + 26), fill=ic + (255,))
        # 內部小圖形（幾何：圓／方／三角輪替）
        if k % 3 == 0:
            d.ellipse((nx - 12, ny - 12, nx + 12, ny + 12), outline=(255, 255, 255, 255), width=6)
        elif k % 3 == 1:
            d.rounded_rectangle((nx - 13, ny - 13, nx + 13, ny + 13), radius=4,
                                outline=(255, 255, 255, 255), width=6)
        else:
            d.polygon([(nx, ny - 14), (nx + 14, ny + 11), (nx - 14, ny + 11)],
                      outline=(255, 255, 255, 255), width=6)

    # 中央「螢幕」與程式碼列
    sw, sh = 300, 196
    sx0, sy0 = cx - sw / 2, cy - sh / 2
    d.rounded_rectangle((sx0 - 10, sy0 - 10, sx0 + sw + 10, sy0 + sh + 10), radius=22,
                        fill=(255, 255, 255, 255), outline=(255, 255, 255, 255), width=8)
    d.rounded_rectangle((sx0, sy0, sx0 + sw, sy0 + sh), radius=14, fill=(15, 23, 42, 255))
    bar_colors = [(96, 165, 250), (52, 211, 153), (251, 191, 36), (244, 114, 182),
                  (96, 165, 250), (129, 140, 248)]
    widths = [190, 140, 210, 120, 170, 90]
    by = sy0 + 22
    for bw_, bc in zip(widths, bar_colors):
        d.rounded_rectangle((sx0 + 24, by, sx0 + 24 + bw_, by + 14), radius=7, fill=bc + (255,))
        by += 28

    # 底部光帶
    d.rectangle((0, H - 14, W, H), fill=(255, 255, 255, 40))
    img.save(os.path.join(OUT_DIR, "cover.png"))
    print("cover.png", img.size)


# ---------------------------------------------------------------- fig1
def fig1():
    W, H = 1800, 730
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    ctext(d, W / 2, 24, "OneStack 五階段循環工作流", F(44, True), INK)
    ctext(d, W / 2, 88, "從需求到發佈，每個階段都有對應技能；全程由 STATE.md 維持狀態", F(20), MUTED)

    stages = [
        (BLUE, "Phase 1", "Think", ["重新定義需求", "六個強迫式問題"]),
        (VIOLET, "Phase 2", "Plan", ["拆 2–5 分鐘任務", "附驗證步驟"]),
        (TEAL, "Phase 3", "Build", ["強制 TDD", "子代理逐任務"]),
        (AMBER, "橫向", "Review / QA", ["生產級審查", "真實環境實測"]),
        (ROSE, "Phase 4", "Ship", ["證據式 PR", "測試輸出入證"]),
        (CYAN, "Phase 5", "Reflect", ["教訓沉澱", "同錯不犯第二次"]),
    ]
    y0, bh, gap, m = 140, 170, 38, 50
    bw = (W - 2 * m - 5 * gap) // 6
    xs = [m + i * (bw + gap) for i in range(6)]

    for i, (color, tag, name, desc) in enumerate(stages):
        x = xs[i]
        rr(d, (x, y0, x + bw, y0 + bh), 16, fill=color, outline=color, width=2)
        rr(d, (x, y0 + 44, x + bw, y0 + bh), 16, fill=WHITE, outline=LINE, width=2,
           corners=(False, False, True, True))
        ctext(d, x + bw / 2, y0 + 13, tag, F(16, True), WHITE)
        ctext(d, x + bw / 2, y0 + 60, name, F(24, True), INK)
        text_block(d, x + 10, y0 + 104, desc, F(17), MUTED, 26, align="center", box_w=bw - 20)
        if i < 5:
            arrow(d, (x + bw + 5, y0 + 85), (xs[i + 1] - 6, y0 + 85), GREY, 4, 13)

    x1c, x6c, yb = xs[0] + bw / 2, xs[5] + bw / 2, y0 + bh
    d.line([(x6c, yb + 4), (x6c, 395), (x1c, 395)], fill=GREY, width=4, joint="curve")
    arrow(d, (x1c, 395), (x1c, yb + 6), GREY, 4, 13)
    lbl, f = "教訓沉澱 → STATE.md，回饋下一輪", F(19)
    lw = tw(d, lbl, f)
    d.rectangle((W / 2 - lw / 2 - 12, 364, W / 2 + lw / 2 + 12, 398), fill=BG)
    d.text((W / 2 - lw / 2, 368), lbl, font=f, fill=MUTED)

    rr(d, (50, 440, W - 50, 510), 14, fill=(239, 246, 255), outline=BLUE, width=3)
    ctext(d, W / 2, 460, "核心骨架 STATE.md — 每個技能第一步讀它，每階段結束寫回它", F(23, True), BLUE)

    pills = [
        (50, (255, 251, 235), AMBER, "onestack-guard（隨時）",
         "破壞性操作前的安全閘門：分級攔截、範圍鎖定、第三方審查"),
        (915, (240, 253, 250), TEAL, "onestack-handoff（隨時）",
         "context 或配額 90% 時：先落地 → 寫 HANDOFF.md → 無縫續作"),
    ]
    for bx, fill_c, out_c, t1, t2 in pills:
        rr(d, (bx, 550, bx + 835, 630), 14, fill=fill_c, outline=out_c, width=3)
        ctext(d, bx + 417, 564, t1, F(20, True), out_c)
        ctext(d, bx + 417, 596, t2, F(16), MUTED)

    ctext(d, W / 2, 668, "小修正（少於 2 步驟）可跳過 think／plan，直接 build → review", F(19), MUTED)
    img.save(os.path.join(OUT_DIR, "fig1-workflow.png"))
    print("fig1-workflow.png", img.size)


# ---------------------------------------------------------------- fig2
def fig2():
    W, H = 1800, 980
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    ctext(d, W / 2, 24, "OneStack 十個技能地圖", F(42, True), INK)

    hw = 860
    rr(d, ((W - hw) / 2, 96, (W + hw) / 2, 152), 28, fill=INK)
    ctext(d, W / 2, 110, "入口 onestack：讀 STATE.md → 依路由表分派到正確階段", F(21, True), WHITE)

    # ① 五階段
    band_header(d, 190, BLUE, "① 五階段主循環（Phase 1 → 5）")
    cards_a = [
        (BLUE, "Phase 1", "onestack-think", "聽痛點不聽功能：六個強迫式問題＋挑戰前提，產出 docs/design.md"),
        (VIOLET, "Phase 2", "onestack-plan", "任務含檔案路徑、驗證步驟、2–5 分鐘可完成、依賴關係 → docs/plan.md"),
        (TEAL, "Phase 3", "onestack-build", "乾淨 context 子代理逐任務；RED→GREEN→REFACTOR 不可跳步"),
        (ROSE, "Phase 4", "onestack-ship", "同步、跑證據、測試輸出貼進 PR、merge 歸檔"),
        (CYAN, "Phase 5", "onestack-retro", "三問拆解 session，教訓寫入 STATE.md＋LESSONS.md（必做）"),
    ]
    m, gap, y_a, h_a = 50, 30, 236, 172
    cw = (W - 2 * m - 4 * gap) // 5
    for i, (c, tag, name, desc) in enumerate(cards_a):
        skill_card(d, (m + i * (cw + gap), y_a, m + i * (cw + gap) + cw, y_a + h_a),
                   c, tag, name, desc, desc_size=16)

    # ② 驗證雙衛
    band_header(d, 454, AMBER, "② 驗證雙衛（每個任務完成、merge 前）")
    cards_b = [
        (AMBER, "橫向 · 審查", "onestack-review",
         "掃 race condition、N+1、信任邊界、被削弱的測試；輸出 [AUTO-FIXED] / [ASK] / [BLOCK] 三標籤，發現必附 file:line"),
        (GREEN, "橫向 · 實測", "onestack-qa",
         "真實瀏覽器／curl／CLI 跑給我看：重現 → 先寫失敗迴歸測試 → 修根因 → 前後輸出對照"),
    ]
    cw2 = (W - 2 * m - gap) // 2
    for i, (c, tag, name, desc) in enumerate(cards_b):
        x = m + i * (cw2 + gap)
        skill_card(d, (x, 500, x + cw2, 500 + 176), c, tag, name, desc, desc_size=17)

    # ③ 隨時保障
    band_header(d, 716, TEAL, "③ 隨時保障（隨插即用）")
    cards_c = [
        (SLATE, "隨時 · 安全", "onestack-guard",
         "破壞性操作分級攔截（硬擋／高／中）、範圍鎖定 freeze、第三方技能與 MCP 安裝前只讀審查"),
        (INDIGO, "隨時 · 交接", "onestack-handoff",
         "context 或配額約 90% 時：先 commit 落地 → 寫 HANDOFF.md → 下個 session 無縫接續"),
    ]
    for i, (c, tag, name, desc) in enumerate(cards_c):
        x = m + i * (cw2 + gap)
        skill_card(d, (x, 762, x + cw2, 762 + 176), c, tag, name, desc, desc_size=17)

    img.save(os.path.join(OUT_DIR, "fig2-skills-map.png"))
    print("fig2-skills-map.png", img.size)


# ---------------------------------------------------------------- fig3
def fig3():
    W, H = 1600, 700
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    ctext(d, W / 2, 24, "STATE.md：跨 session 的狀態核心", F(40, True), INK)

    def panel(box, color, title, steps):
        x0, y0, x1, y1 = box
        rr(d, box, 16, fill=WHITE, outline=color, width=3)
        rr(d, (x0, y0, x1, y0 + 48), 16, fill=color, outline=color, width=2,
           corners=(True, True, False, False))
        ctext(d, (x0 + x1) / 2, y0 + 12, title, F(21, True), WHITE)
        fy = y0 + 70
        f = F(17)
        for i, s in enumerate(steps):
            d.ellipse((x0 + 20, fy + 2, x0 + 46, fy + 28), fill=color)
            ctext(d, x0 + 33, fy + 6, str(i + 1), F(15, True), WHITE)
            lines = wrap(d, s, f, (x1 - x0) - 70)
            text_block(d, x0 + 58, fy, lines, f, INK, 25)
            fy += max(30, len(lines) * 25) + 16

    panel((60, 110, 470, 540), BLUE, "Session N（本次工作）", [
        "載入任何 onestack 技能 → 第一步讀 STATE.md",
        "執行工作：think → plan → build → review → ship",
        "結束前寫回：phase / decisions / lessons",
    ])
    panel((1130, 110, 1540, 540), TEAL, "Session N+1（或壓縮後）", [
        "讀 STATE.md → 承載上次教訓與決策",
        "不用重新爭論、不重犯舊錯",
        "無縫續作，直接接上下一步",
    ])

    # 中央 STATE.md 文件卡
    dx0, dy0, dx1, dy1 = 640, 110, 960, 540
    rr(d, (dx0, dy0, dx1, dy1), 16, fill=WHITE, outline=INK, width=3)
    rr(d, (dx0, dy0, dx1, dy0 + 46), 16, fill=INK, outline=INK, width=2,
       corners=(True, True, False, False))
    ctext(d, (dx0 + dx1) / 2, dy0 + 11, "STATE.md（專案根目錄）", F(19, True), WHITE)

    fields = [("phase", "目前階段"), ("decisions", "關鍵決策"), ("lessons", "教訓一行一條"),
              ("scope_lock", "範圍鎖定"), ("mode", "tdd / prototype")]
    subs = [("LESSONS.md", "長期教訓庫"), ("HANDOFF.md", "斷點交接")]
    fy = dy0 + 70
    fk, fv = F(17, True), F(17)
    for k, v in fields:
        d.text((dx0 + 26, fy), k, font=fk, fill=BLUE)
        d.text((dx0 + 26 + tw(d, k, fk) + 8, fy), "— " + v, font=fv, fill=INK)
        fy += 34
    fy += 6
    d.line([(dx0 + 26, fy), (dx1 - 26, fy)], fill=LINE, width=2)
    fy += 14
    for k, v in subs:
        d.text((dx0 + 26, fy), k, font=fk, fill=VIOLET)
        d.text((dx0 + 26 + tw(d, k, fk) + 8, fy), "— " + v, font=fv, fill=INK)
        fy += 34
    ctext(d, (dx0 + dx1) / 2, fy + 14, "模板：STATE_TEMPLATE.md", F(15), MUTED)

    # 左右箭頭
    ymid = 325
    arrow(d, (478, ymid), (632, ymid), BLUE, 5, 16)
    ctext(d, 555, ymid - 30, "寫回", F(18, True), BLUE)
    arrow(d, (968, ymid), (1122, ymid), TEAL, 5, 16)
    ctext(d, 1045, ymid - 30, "讀入", F(18, True), TEAL)

    ctext(d, W / 2, 600, "狀態不落地就等於沒做 — 每階段結束更新 STATE.md 的 phase 與 decisions",
          F(24, True), ROSE)
    img.save(os.path.join(OUT_DIR, "fig3-state.png"))
    print("fig3-state.png", img.size)


# ---------------------------------------------------------------- fig4
def fig4():
    W, H = 1600, 750
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    ctext(d, W / 2, 24, "四條鐵律", F(44, True), INK)
    ctext(d, W / 2, 84, "所有 onestack 技能共同遵守的底線", F(20), MUTED)

    rules = [
        (BLUE, "1", "證據優於宣告",
         "沒親眼跑過的測試，不准說「完成」。沒跑過就明說「未驗證」，絕不假裝有。"),
        (VIOLET, "2", "TDD 預設開",
         "預設 RED → GREEN → REFACTOR。原型模式須在 STATE.md 寫 mode: prototype 並附過期條件（最多 3 個任務，到期回歸 TDD）。"),
        (TEAL, "3", "狀態不落地就等於沒做",
         "每階段結束更新 STATE.md 的 phase 與 decisions；教訓寫入 lessons，否則下個 session 從零開始。"),
        (ROSE, "4", "破壞性操作先過 guard",
         "rm -rf、force-push、DROP TABLE、git reset --hard 一律先載入 onestack-guard，列出將失去什麼並確認後才執行。"),
    ]
    m, gap, ch = 60, 40, 270
    cw = (W - 2 * m - gap) // 2
    for i, (color, num, title, body) in enumerate(rules):
        x = m + (i % 2) * (cw + gap)
        y = 130 + (i // 2) * (ch + 30)
        rr(d, (x, y, x + cw, y + ch), 16, fill=WHITE, outline=color, width=3)
        d.ellipse((x + 30, y + 28, x + 90, y + 88), fill=color)
        ctext(d, x + 60, y + 41, num, F(30, True), WHITE)
        d.text((x + 108, y + 42), title, font=F(28, True), fill=INK)
        lines = wrap(d, body, F(19), cw - 64)
        text_block(d, x + 32, y + 112, lines, F(19), INK, 31)
    img.save(os.path.join(OUT_DIR, "fig4-rules.png"))
    print("fig4-rules.png", img.size)


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    cover()
    fig1()
    fig2()
    fig3()
    fig4()
    print("done ->", OUT_DIR)
