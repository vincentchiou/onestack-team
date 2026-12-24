# OneStack Team Skill 從零到一：誕生、調校與打包關鍵歷程

![OneStack Team Skill 誕生與調校五大階段關鍵歷程](../images/fig5-creation-process.png)

> 本文件忠實記錄 **OneStack Team（`onestack-team`）** 這套「一人公司多 Agent 團隊協同作業系統」技能，在本對話中如何從最初的單一規格檔，歷經盤點、資產整合、核心規格重構、全域雙向同步、斷點記憶保護到圖文並茂文件交付的完整產生與調校過程。

---

## 第一章：緣起與核心目標

### 1.1 使用者的初始需求
一切始於一個明確的實戰目標：將 `H:\我的雲端硬碟\Agent\skills\onestack-team` 這套融合「一人公司（One-Person Company / OPC）」與「槓桿思維」的 Agent Skill，連同圖文並茂的說明文件與視覺素材，一併整理打包並準備更新發布至 GitHub 公開倉庫。

### 1.2 初始盤點的關鍵發現
在動手改寫之前，系統首先對本機與雲端環境進行全面盤點，發現了三個關鍵事實：

1. **原始技能尚處於基礎版**：`H:\我的雲端硬碟\Agent\skills\onestack-team` 目錄下僅有一個 `SKILL.md`（158 行），內容主要聚焦於基礎的多代理協調流程，尚未完整融入「一人公司」的定位與視覺資產。
2. **分散於不同位置的寶貴資產**：
   - 在本機全域設定 `C:\Users\user\.gemini\config\skills\onestack-team\SKILL.md` 中，已存在更新版的角色與觸發條件設定。
   - 在 `H:\我的雲端硬碟\Agent\project\onestack\OneStack-說明\` 專案夾內，早已沉澱了完整的圖文說明資產（包含 6 張圖檔、2 張 A4 橫版全景架構海報、完整指南 `.md` 與 `.docx`，以及 Python 自動產圖與轉檔腳本）。
3. **GitHub 遠端環境就緒**：透過 `gh auth status` 確認已登入 `vincentchiou` 帳號，且 `vincentchiou/onestack-team` 倉庫尚未建立，可直接進行標準化建置與發布。

---

## 第二章：五大階段關鍵產生與調校過程

以下為 `onestack-team` Skill 在本對話中從無到有、由淺入深演進的五大核心階段：

### 階段一：現況盤點與資產探索（Discovery & Audit）
- **目的**：避免重複造輪子，先把散落各處的既有成果全部找出來。
- **關鍵動作**：
  - 檢查 `onestack-team` 目錄結構與 Git 狀態。
  - 讀取原始 `SKILL.md`（158 行）與設計參考來源（包含 `gstack-codex`、`A Team`、`mstack`、`Team Avatar`、`codex-agent-team`、`OPC` 等六套框架精華）。
  - 盤點 `OneStack-說明` 資料夾內的圖片、Word 說明書與 `make_diagrams.py`、`md2docx.py` 兩支自動化工具。
  - 檢視同一 GitHub 帳號下其他技能倉庫（如 `antigravity-ai-skills-collection`、`antigravity-visual-infographic-deck`）的排版規範，作為專案主頁設計標竿。

### 階段二：結構化打包與圖文匯入（Packaging & Assets）
- **目的**：將單薄的 `SKILL.md` 升級為「開箱即用」的完整技能套件。
- **關鍵動作**：
  - 在 `H:\我的雲端硬碟\Agent\skills\onestack-team\` 下建立三大標準子目錄：`images/`、`docs/`、`tools/`。
  - 匯入 8 張高解析視覺圖檔（含 A4 橫式全景架構海報 `onestack-team-a4-landscape-v2.png`、五階段工作流、技能地圖、狀態機制、四條鐵律與封面圖）。
  - 複製並重新命名正式指南檔案至 `docs/OneStack-一人公司與多Agent協同指南.md` 與 `.docx`。
  - 納入 `tools/make_diagrams.py` 與 `tools/md2docx.py`，讓後續維護者也能一鍵重新繪圖與轉出 Word 文件。

![OneStack Team 一人公司全景架構海報](../images/onestack-team-a4-landscape-v2.png)

### 階段三：核心規格重構與雙向同步（Skill Upgrade & Sync）
- **目的**：讓 AI 在載入 `onestack-team` 時，能真正以「一人公司總協調者」的思維運作。
- **關鍵調校內容**：
  1. **強化觸發條件（YAML Frontmatter）**：將「一人公司」、「富人思考」、「一人公司多AGENT」、「團隊式開發」、「平行處理」等關鍵詞寫入 `description`，確保高精準度自動喚醒。
  2. **確立 7 大協調原則**：依能力組隊、先明確後平行、單一責任區、獨立驗收、證據完成、狀態可接續（`STATE.md`）、小步整合。
  3. **建立 8 大數位主管角色路由表**：將抽象的開發流程對應到具體職能與 OneStack 子技能。
  4. **雙地同步落地**：寫入 `H:\我的雲端硬碟\Agent\skills\onestack-team\SKILL.md` 後，立即同步複製至本機全域目錄 `C:\Users\user\.gemini\config\skills\onestack-team\SKILL.md`，確保任何專案都能直接調用最新版本。

![OneStack 十大技能架構地圖](../images/fig2-skills-map.png)

### 階段四：旗艦說明主頁與斷點保護（Docs & Checkpoint）
- **目的**：讓外部開發者與自己都能看懂系統全貌，並在對話意外中斷時不遺失任何進度。
- **關鍵動作**：
  - 撰寫圖文並茂的 `README.md`（9,924 bytes），完整呈現全景架構圖、ASCII 組織層級圖、8 大角色權責矩陣表、5 階段循環說明、`STATE.md` YAML 範例、安裝步驟與召喚指令。
  - **實戰觸發「斷點保護機制」**：在準備進入 Git 發布階段時，對話遇到了內容安全過濾重試與配額上限，使用者指示「先做紀錄并暫停」。系統立即在根目錄產出 `CHECKPOINT.md`，精確記錄已完成資產、規格版本與接下來待執行的 4 個 GitHub 發布指令，實踐了 **「狀態不落地，就等於沒做」** 的核心鐵律。

### 階段五：歷程沉澱與圖文手冊交付（Retro & Delivery）
- **目的**：將本次對話的建構經驗轉化為可閱讀、可傳承的正式文件資產。
- **關鍵動作**：
  - 新增 `tools/make_creation_diagram.py`，繪製專屬的五階段演進圖解（`images/fig5-creation-process.png`）。
  - 編寫本篇完整歷程指南，並透過 `tools/md2docx.py` 自動排版產出微軟正黑體、全彩表格與圖文並茂的 Word 文件（`.docx`）。

---

## 第三章：Skill 核心架構與運作原理總覽

經過上述五個階段的調校與訓練，定型後的 `onestack-team` Skill 具備以下三大核心支柱：

### 3.1 八大數位主管角色路由矩陣

| 能力角色 | 核心責任 | OneStack 對應模組 |
|---|---|---|
| **🎯 產品與需求總監** | 界定痛點、使用者情境、成功條件與範圍邊界 | `onestack-think` |
| **📐 架構與計畫總監** | 探索程式庫、工作圖拆解、依賴關係解耦與驗收方式 | `onestack-plan` |
| **💻 核心實作工程師** | 負責有界工作區隔離實作，並以 TDD 測試驅動驗證 | `onestack-build` |
| **🔍 規格審查官** | 交叉核對交付物是否符合需求、防範漏做或功能漂移 | `onestack-review` |
| **🛡️ 品質與安全審查官** | 檢查錯誤處理、信任邊界、並發、效能與高危操作風險 | `onestack-review` / `onestack-guard` |
| **🧪 QA 驗證總監** | 以真實瀏覽器（Playwright）、API 或 CLI 實測證明行為 | `onestack-qa` |
| **🚢 發佈與覆盤官** | 準備證據式交付，並將教訓沉澱為永久知識資產 | `onestack-ship` / `onestack-retro` |
| **🔄 狀態交接管家** | 監控上下文與配額，實現跨 Session 無痛交接續命 | `onestack-handoff` |

### 3.2 五階段閉環循環工作流

![OneStack 五階段循環工作流](../images/fig1-workflow.png)

1. **Think（思考階段）**：拒絕盲目動手寫程式，先釐清問題本質、受眾與最小可行範圍。
2. **Plan（計畫階段）**：建立可驗證的工作圖，明確切分獨立工作軌道與檔案責任區。
3. **Build（實作階段）**：多代理隔離執行，預設開啟 TDD（先寫失敗測試 → 實作通過 → 重構）。
4. **Review / QA（橫向審查與實測）**：實作者不審查自己的成果，透過獨立規格審查與真實測試命令把關。
5. **Ship & Reflect（發佈與覆盤）**：附上測試輸出證據完成交付，並將踩坑經驗寫入教訓紀錄。

### 3.3 核心骨架 `STATE.md` 與四條鐵律

![STATE.md 跨 session 機制](../images/fig3-state.png)

為了讓一人公司在長週期專案、對話壓縮或額度中斷後仍能秒速恢復戰力，每個專案都透過 `STATE.md` 維護單一真理來源：

```yaml
team_execution:
  goal: "完成專案模組開發與自動化驗證"
  tasks:
    - id: "T1"
      role: "核心實作工程師"
      status: "done_verified"
      files: ["src/example.ts"]
      validation: "npm test -- example.test.ts — passed"
  decisions: []
  blockers: []
  next: "交由 QA 驗證總監執行端對端測試"
```

同時，整個團隊嚴格遵守四大工程守則：

![一人公司四條鐵律](../images/fig4-rules.png)

---

## 第四章：產出檔案清單與後續一鍵發布指令

### 4.1 套件目錄結構一覽

| 檔案 / 目錄路徑 | 類型 | 用途說明 |
|---|---|---|
| `SKILL.md` | 核心規格 | Agent Skill 定義檔，含 YAML 觸發詞、角色表與 5 階段協議 |
| `README.md` | 專案主頁 | GitHub 旗艦級圖文說明文件，含架構圖、矩陣表與安裝指引 |
| `CHECKPOINT.md` | 斷點記錄 | 跨日接續執行之狀態保存檔 |
| `docs/OneStack-一人公司與多Agent協同指南.docx` | Word 手冊 | OneStack 完整運作原理與指南 |
| `docs/OneStack-Team-Skill誕生與調校關鍵歷程.docx` | Word 歷程 | 本文件（記錄 Skill 從零到一的產生與調校關鍵過程） |
| `images/` | 視覺資產 | 含全景海報、五階段循環、技能地圖、狀態機制、鐵律與本歷程圖 |
| `tools/` | 自動化腳本 | `make_diagrams.py`、`make_creation_diagram.py`、`md2docx.py` |

### 4.2 後續 GitHub 公開發布指令參考

當準備好將整包套件推上 GitHub 公開倉庫時，只需依序執行以下指令即可完成發布：

```powershell
cd "H:\我的雲端硬碟\Agent\skills\onestack-team"
git init
git add .
git commit -m "feat: 發布 OneStack Team 一人公司多 Agent 協同技能包與完整圖文指南"
gh repo create onestack-team --public --source=. --remote=origin --push
gh repo edit --description "OneStack Team：一人公司多 Agent 團隊協同作業系統" --add-topic "antigravity" --add-topic "agent-skill" --add-topic "multi-agent"
```

---

*本歷程文件由 OneStack Team 自動化文件管線編纂並轉換為圖文並茂之 Word 格式，完整留存技能建構與調校之關鍵脈絡。*
