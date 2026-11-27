# 🚀 OneStack Team：一人公司多 Agent 團隊協同作業系統
### ⚡ One-Person Company (OPC) Multi-Agent Orchestration Skill for Antigravity & Claude Code
> **跳脫單線性時間限制，建立自運轉系統；透過多代理協同管線，打造高產能的一人工程團隊！**

[![Antigravity Skill](https://img.shields.io/badge/Antigravity-Agent%20Skill-blueviolet?style=for-the-badge&logo=google)](https://github.com/vincentchiou/onestack-team)
[![Architecture](https://img.shields.io/badge/Architecture-One--Person%20Company%20(OPC)-gold?style=for-the-badge)](https://github.com/vincentchiou/onestack-team)
[![Multi-Agent](https://img.shields.io/badge/Orchestration-Multi--Agent%20Swarm-crimson?style=for-the-badge)](https://github.com/vincentchiou/onestack-team)
[![License](https://img.shields.io/badge/License-MIT-emerald?style=for-the-badge)](https://github.com/vincentchiou/onestack-team)

---

## 🖼️ 全景架構導覽 (Architecture Overview)

![OneStack Team 一人公司全景架構導覽](images/onestack-team-a4-landscape-v2.png)

---

## 💡 核心心法：槓桿思維與一人公司架構 (Leverage Mindset & OPC Architecture)

### 1. 核心理念：以系統取代人力重複消耗
- **傳統線性模式**：單兵作業、事必躬親，生產力受限於個人的單工時間。
- **現代系統思維**：**建立可重複運行的架構、善用自動化工具與多代理分工**。
  - **程式碼與自動化**：一次建置，零邊際成本重複調用。
  - **AI 智能協同**：透過專職化的多 Agent 角色，負責不同領域的工程任務。

在 AI 代理時代，開發者擔任 **系統總協調者（Chief Coordinator）**，透過 `onestack-team` 技能，調度多個專門角色的代理人協同推進專案。

```text
       ┌────────────────────────────────────────────────────────┐
       │     一人公司 系統總協調者 / 開發者 (You / User)            │
       └───────────────────────────┬────────────────────────────┘
                                   │ 定義目標、做關鍵決策、終端驗收
                                   ▼
       ┌────────────────────────────────────────────────────────┐
       │   協調中樞：OneStack Team 主代理 (Chief Coordinator)     │
       │   - 狀態治理 (STATE.md)                                 │
       │   - 責任邊界劃分 (Scope Lock)                            │
       │   - 獨立驗收與成果整合                                    │
       └─────┬──────────────┬──────────────┬──────────────┬─────┘
             │              │              │              │
    ┌────────▼───────┐┌─────▼────────┐┌────▼────────┐┌────▼────────┐
    │ 🎯 需求分析    ││ 📐 架構拆解   ││ 💻 模組實作  ││ 🔍 規格審查   │
    │ onestack-think ││ onestack-plan││ onestack-build│ onestack-review
    └────────────────┘└──────────────┘└─────────────┘└─────────────┘
             │              │              │              │
    ┌────────▼───────┐┌─────▼────────┐┌────▼────────┐┌────▼────────┐
    │ 🧪 自動化 QA   ││ 🛡️ 安全防護   ││ 🚢 交付發佈  ││ 🧠 經驗沉澱   │
    │  onestack-qa   ││onestack-guard││onestack-ship ││onestack-retro │
    └────────────────┘└──────────────┘└─────────────┘└─────────────┘
```

---

## 👥 八大專業角色職能矩陣 (Agent Role Matrix)

主代理擔任協調者，保有整體目標、範圍、整合和對使用者回報的責任。其餘角色按需要即時選用：

| 職能角色 | 核心責任 | 工作定位 | OneStack 模組 |
|---|---|---|---|
| **🎯 需求分析** | 痛點剖析、使用者情境、成功指標界定、收斂邊界 | 確保目標明確，避免無效產出 | `onestack-think` |
| **📐 架構與計畫** | 探索程式庫、工作圖拆解、依賴解耦、定義驗收準則 | 拆分為可獨立平行的任務單元 | `onestack-plan` |
| **💻 模組實作** | 有界工作區隔離實作、落實測試驅動（TDD） | 專注執行，代碼與測試雙向通過 | `onestack-build` |
| **🔍 規格審查** | 交叉核對交付物是否符合需求、防範功能漂移 | 獨立於實作者之外的規格把關 | `onestack-review` |
| **🛡️ 品質與安全** | 檢查並發、記憶體、信任邊界、攔截高危指令 | 守護專案穩定度與資產安全 | `onestack-review` / `onestack-guard` |
| **🧪 QA 驗證** | 真實瀏覽器（Playwright）、真實 API 與 CLI 運作驗證 | 以客觀運行記錄作為完成依據 | `onestack-qa` |
| **🚢 交付發佈** | 整合實測證據、打包交付物、開立高品質 PR / Release | 規格化的交付標準 | `onestack-ship` |
| **🧠 經驗沉澱** | 萃取經驗教訓，沉澱至 `LESSONS.md` 與狀態骨架中 | 持續優化流程，累積專案資產 | `onestack-retro` |
| **🔄 狀態交接** | 監控上下文與配額，無痛交接跨 session 狀態 | 維持長時間任務的連續性 | `onestack-handoff` |

---

## 🔄 五階段循環工作流 (5-Stage Operational Loop)

![OneStack 五階段循環工作流](images/fig1-workflow.png)

1. **Think（思考階段）**：明確問題本質、界定範圍與驗收標準。
2. **Plan（計畫階段）**：確立可驗證工作圖、相依順序與單元測試計畫。
3. **Build（實作階段）**：隔離工作區實作，先測後寫（TDD）。
4. **Review / QA（審查與驗證）**：獨立審核規格符合度，並透過真實指令進行驗證。
5. **Ship & Reflect（發佈與覆盤）**：檢附證據後交付，並將經驗沉澱至專案文件。

---

## 🧠 核心骨架：STATE.md 跨 Session 記憶機制

**「狀態不落地，就等於沒做！」**

面對長週期任務或跨 Session 開發，`STATE.md` 作為單一真理來源，確保系統狀態持續可追溯：

![STATE.md 跨 session 機制](images/fig3-state.png)

在任務執行過程中，專案根目錄的 `STATE.md` 會持續更新：

```yaml
# STATE.md 範例
phase: "build"
mode: "tdd"
scope_lock:
  - "src/auth/*"
  - "tests/auth/*"

decisions:
  - id: "D01"
    context: "認證模組設計"
    choice: "採用 JWT + Refresh Token"
    reason: "便於服務擴展"

team_execution:
  goal: "完成登入鑑權與單元測試"
  tasks:
    - id: "T1"
      role: "實作者"
      status: "done_verified"
      files: ["src/auth/jwt.ts"]
      validation: "npm test -- tests/jwt.test.ts — PASSED (12/12)"
  next: "交由 QA 角色執行端對端測試"

lessons:
  - "情境：Token 過期測試 ➔ 本地時間未 mock ➔ 下次：使用測試時鐘套件"
```

---

## 🛡️ 四條工程守則 (The 4 Core Principles)

![四條守則](images/fig4-rules.png)

1. **證據優於宣告**：實際執行並通過驗證後，方標記為完成。
2. **測試驅動開發**：先確立驗證標準，再行編寫功能程式碼。
3. **狀態持續沉澱**：關鍵決策與階段進度落盤儲存於 `STATE.md`。
4. **邊界防護機制**：高風險操作或破壞性異動須主動確認。

---

## 🗺️ 技能架構地圖 (Skills Architecture Map)

![技能地圖](images/fig2-skills-map.png)

---

## 📥 安裝與使用指引 (Installation & Quickstart)

### 1. 專案工作區安裝
將本 repo 的技能目錄放入專案的 `.agent/skills/` 目錄：
```bash
git clone https://github.com/vincentchiou/onestack-team.git
cp -r onestack-team/ .agent/skills/onestack-team/
```

### 2. 全域安裝
- **Windows**:
  ```powershell
  Copy-Item -Path "SKILL.md" -Destination "$env:USERPROFILE\.gemini\config\skills\onestack-team\SKILL.md"
  ```
- **macOS / Linux**:
  ```bash
  mkdir -p ~/.gemini/config/skills/onestack-team
  cp SKILL.md ~/.gemini/config/skills/onestack-team/SKILL.md
  ```

### 3. 對話召喚指令範例
在支援 Agent Skills 的環境中輸入：
```text
請啟動「一人公司多 Agent 團隊協同作業 (onestack-team)」，幫我統籌規劃這個新專案：[專案目標]。
請先建立 STATE.md，並依據需求安排分工執行！
```

---

## 📦 專案資源總覽 (Deliverables)

- 📜 **[`SKILL.md`](SKILL.md)**：標準 Agent Skill 定義檔，具備多角色分工規格與執行協議。
- 📑 **[`docs/OneStack-一人公司與多Agent協同指南.docx`](docs/OneStack-一人公司與多Agent協同指南.docx)**：排版完整、圖文並茂的正式指南手冊。
- 📝 **[`docs/OneStack-一人公司與多Agent協同指南.md`](docs/OneStack-一人公司與多Agent協同指南.md)**：完整章節之 Markdown 深度指南。
- 🖼️ **[`images/`](images/)**：包含 A4 橫版架構圖、五階段工作流、狀態機制與四大守則圖檔。
- 🧭 **[OneStack Team 資訊圖表](onestack-team-infographic.png)**：五階段工作流與協作原則速覽。
- 🗂️ **[功能與呼叫方式速查](onestack-team-usage-guide.png)**：十個技能的用途與斜線指令。
- 🛠️ **[`tools/`](tools/)**：包含自動化產圖腳本（`make_diagrams.py`）與 Markdown 轉 Word 工具（`md2docx.py`）。

---

## 📄 授權條款 (License)

本專案採用 **[MIT License](LICENSE)** 開源授權。
