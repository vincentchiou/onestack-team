# OneStack 合體開發工作流 — 完整指南

![OneStack 封面插畫：五階段循環的軟體開發工作流](../images/cover.png)

> 整合五套方法論精華的 AI 開發技能包：**10 個技能、5 個階段、1 個核心骨架**（STATE.md）｜ 整理日期：2026-11-26

## 1. OneStack 是什麼

OneStack 是一套安裝在 OpenCode 的**全域技能包**，把五套知名開發方法論的精華整合成一條可執行的工作流：從需求定義、計畫、實作、審查實測，到發佈與教訓沉澱，每個階段都有對應技能，全程以 `STATE.md` 維持跨 session 的狀態記憶。

**核心特色：**

- **10 個技能**：1 個入口路由 + 5 個階段 + 2 個驗證 + 2 個隨插即用保障
- **五階段循環**：Think → Plan → Build → Review/QA → Ship → Reflect
- **證據文化**：沒親眼跑過的測試，不准說「完成」
- **知識複利**：每次 session 結束沉澱教訓，下個 session 不再從零開始

### 1.1 五個來源，各取所長

| 來源 | 取其精華 |
|---|---|
| gstack（Garry Tan） | 生產級審查、真實瀏覽器 QA、證據式發佈 |
| Superpowers（obra） | 強制 TDD、子代理逐任務開發 |
| GSD Core | STATE.md context 工程、fresh-context 規劃 |
| Compound Engineering | 每次都沉澱教訓（capture what you learned） |
| superskills | context/配額續命機制、第三方技能審查 |

### 1.2 技能檔案位置

所有技能是標準 OpenCode 技能（`SKILL.md`），安裝於全域技能目錄：

```text
~/.config/opencode/skills/onestack/SKILL.md        ← 入口/路由
~/.config/opencode/skills/onestack-think/SKILL.md
~/.config/opencode/skills/onestack-plan/SKILL.md
~/.config/opencode/skills/onestack-build/SKILL.md
~/.config/opencode/skills/onestack-review/SKILL.md
~/.config/opencode/skills/onestack-qa/SKILL.md
~/.config/opencode/skills/onestack-ship/SKILL.md
~/.config/opencode/skills/onestack-retro/SKILL.md
~/.config/opencode/skills/onestack-guard/SKILL.md
~/.config/opencode/skills/onestack-handoff/SKILL.md
```

## 2. 核心骨架：STATE.md

**每次載入任何 onestack 技能，第一步永遠是：讀 STATE.md（不存在就依模板建立）。**

![STATE.md 跨 session 狀態機制示意圖](../images/fig3-state.png)

STATE.md 位於專案根目錄，記錄：

- `phase` — 目前處於哪個階段（plan / build / …）
- `decisions` — 關鍵決策，避免下個 session 重新爭論
- `lessons` — 教訓一行一條，格式為「情境 → 錯在哪 → 下次的具體做法」
- `scope_lock` — 範圍鎖定（guard 設定後只准動指定目錄）
- `mode` — `tdd` 或 `prototype`（原型模式必須附過期條件）

**為什麼重要**：對話壓縮、新 session 開啟、context 重置都不會迷路——**狀態不落地，就等於沒做**。教訓寫進 STATE.md 後，下個 session 讀它就承載了這次的經驗。

## 3. 十個技能總覽（路由表）

![OneStack 十個技能地圖](../images/fig2-skills-map.png)

| 階段 | 技能 | 一句話用途 | 何時使用 |
|---|---|---|---|
| 1 Think | `onestack-think` | 六個強迫式問題重定義需求 | 新功能／模糊需求，寫程式前 |
| 2 Plan | `onestack-plan` | 拆成 2–5 分鐘小任務＋測試計畫 | 需求確認後要拆任務時 |
| 3 Build | `onestack-build` | 逐任務 TDD 實作（子代理隔離） | 執行 `docs/plan.md` 時 |
| Review | `onestack-review` | 抓測試漏掉的生產級 bug | 每任務完成、merge 前 |
| QA | `onestack-qa` | 真實瀏覽器／API／CLI 實測 | 有可運行的驗證通道時 |
| 4 Ship | `onestack-ship` | 證據式 PR（測試輸出入證） | 測試全綠、要開 PR 時 |
| 5 Reflect | `onestack-retro` | 教訓沉澱，同錯不犯第二次 | session 結束前（必做） |
| 隨時 | `onestack-guard` | 破壞性操作閘門＋範圍鎖定＋第三方審查 | `rm -rf`／force-push／裝 MCP 前 |
| 隨時 | `onestack-handoff` | `HANDOFF.md` 續命交接 | context 或配額約 90% 時 |
| 入口 | `onestack` | 路由器：讀 STATE.md、分派階段 | 不確定該用哪個技能時 |

## 4. 五階段主循環

![OneStack 五階段循環工作流](../images/fig1-workflow.png)

**典型流程：**

```text
onestack-think   → 寫出設計文件、更新 STATE.md (phase: plan)
onestack-plan    → 任務清單 + 測試計畫 (phase: build)
onestack-build   → 逐任務 TDD 實作
onestack-review  → 每任務後審查 → onestack-qa 實測
onestack-ship    → 證據式 PR
onestack-retro   → 教訓寫入 STATE.md lessons + LESSONS.md
```

**節奏說明：**

- **小修正（少於 2 步驟）**：可跳過 think／plan，直接 build → review。
- **Review 與 QA 是橫向技能**：不佔階段名額，但每個任務完成、merge 前都該跑。
- **Reflect 必做**：沒有 retro，每個 session 都從零開始——這正是 AI 開發最大的浪費。

## 5. 十個技能詳解

### 5.1 `onestack-think` — 需求定義（Phase 1）

- **定位**：寫任何程式碼之前的強迫式提問，把模糊需求重定義成可交付的設計。
- **何時用**：新功能、模糊需求、動工前。
- **流程**：
  1. 聽痛點，不聽功能——追問具體例子（「能舉一個實際發生過的例子嗎？」「現在怎麼解決的？」「誰受影響？多頻繁？」），不接受假設性回答。
  2. 六個強迫式問題**逐一問，不一次丟**：真正痛點是什麼？替代方案為何不夠？不做會怎樣？最窄的可交付切片？成功長什麼樣？何時會放棄這個想法？
  3. 至少**挑戰一條前提**：明說「我要挑戰你的框架」，指出需求中矛盾或多餘之處。
  4. 覆述確認（playback）：用自己的話重述需求，等對方糾正。
- **產出**：`docs/design.md` ＋ 更新 STATE.md（`phase: plan`）。

### 5.2 `onestack-plan` — 計畫（Phase 2）

- **定位**：把已確認的設計轉成「可驗證、可平行執行」的任務清單。
- **何時用**：design.md 就緒後；或有人直接給你規格要你規劃。
- **任務嚴格規格**（每任務缺一不可）：
  - **確切檔案路徑**（要改哪個檔）
  - **驗證步驟**（哪條測試指令、哪個畫面證明它好了）
  - **2–5 分鐘可完成**（超過就再拆）
  - **依賴關係**（哪個任務必須先完成）
- **工程審查**（同一 session 內自問）：資料流每一跳有沒有信任邊界？每個任務失敗時會怎樣、有沒有測試覆蓋？哪些任務要單元測試、哪些要整合測試？計畫須在乾淨 context 驗證過。
- **產出**：`docs/plan.md` ＋ 更新 STATE.md（`phase: build`）。

### 5.3 `onestack-build` — 實作（Phase 3）

- **定位**：強制 TDD ＋ 子代理隔離，把計畫逐任務變成可運作的程式碼。
- **前置**：讀 STATE.md；若 `mode: prototype`，跳過 TDD 但**必須檢查過期條件**——已到期就先跑 `onestack-retro` 補回測試再繼續。
- **流程**：
  1. **逐任務執行**（依 `docs/plan.md` 順序），每任務一個乾淨 context 的子代理——任務間不互相污染、單一任務失敗不拖垮整個 session。
  2. **TDD 循環（預設，不可跳步）**：RED → 先寫會失敗的測試；GREEN → 寫最小程式碼讓它通過（不許超前設計）；REFACTOR → 綠了才重構，測試保持綠。
  3. **鐵律**：測試前寫的程式碼一律重寫到測試之下。
  4. 每個任務結束：跑**該任務的測試＋相關既有測試**，貼出輸出。
- **產出**：通過的程式碼與測試 ＋ 更新 STATE.md。

### 5.4 `onestack-review` — 生產級審查

- **定位**：抓「測試漏掉的 bug」，不是重跑測試。
- **審查清單（按順序掃）**：
  1. **並發**：race condition、共享狀態、重複提交
  2. **查詢**：N+1、缺索引、無界的迴圈／查詢
  3. **信任邊界**：外部輸入沒驗證？路徑穿越？注入？
  4. **錯誤處理**：靜默吞掉的例外、失敗後狀態不一致
  5. **測試完整性（gate integrity）**：任何被削弱的測試——加了 skip、延長 timeout、改快照、壓掉警告——**必須點名送交人工確認**
  6. **計畫符合度**：跟 `docs/plan.md` 對照，有沒有偷加／偷減範圍
- **輸出三標籤（不可含糊）**：`[AUTO-FIXED]` 顯而易見的已修＋diff 摘要；`[ASK]` 需判斷的，列選項等決定；`[BLOCK]` 嚴重問題（資料損失／安全／測試被動過），修完前不准 merge。每個發現必附 **file:line**。

### 5.5 `onestack-qa` — 實測

- **定位**：證據優於宣告——**跑給我看，不要描述你認為它會怎樣**。
- **選驗證通道**：Web UI 用真實瀏覽器（開頁面→點流程→截圖／讀 console）；HTTP API 用實際請求（狀態碼、回應體、錯誤處理）；CLI 真的執行（輸出與 exit code）；無法執行就**明說「無法實測」**，列出手動步驟交給人，不准謊報通過。
- **流程（重現 → 迴歸 → 修復）**：
  1. 觸發問題，保存重現步驟與實際輸出
  2. 先寫一個**會失敗**的迴歸測試
  3. 修根因（不是繞過症狀）
  4. 重跑同一驗證，**前後輸出對照**
- **產出**：重現證據、迴歸測試、修復 diff、前後對照輸出。

### 5.6 `onestack-ship` — 證據式發佈（Phase 4）

- **定位**：證據進 PR，測試結果就是發佈門票。
- **流程**：
  1. **同步前置**：`git status` 必須乾淨（有未提交工作先處理）；`git fetch && git rebase origin/main`（或依專案慣例）。
  2. **跑證據（不可省）**：專案自己的檢查（typecheck／lint／build）＋ 與本次變更**相關**的測試，貼出實際輸出摘要（通過數、失敗數）。無測試覆蓋的變更要在 PR 內明說。
  3. **開 PR**：開頭三行放證據（`Tests: <通過/總數>（新增 <n> 個）` 等）。
  4. merge ＋ 歸檔本階段（更新 STATE.md，準備下一循環）。
- **產出**：帶證據的 PR、merge、歸檔。

### 5.7 `onestack-retro` — 知識複利（Phase 5）

- **定位**：沉澱教訓，同錯誤不犯第二次——**必做**，否則每個 session 都從零開始。
- **流程**：
  1. 拆解這次 session（有證據，不憑印象）：**什麼順利？**（哪個方法幫了忙）**什麼卡住了？**（重複嘗試超過 2 次的、讀錯檔案的、假設錯的）**有沒有重犯舊錯？**（先讀 STATE.md `lessons` 與 `LESSONS.md` 比對）
  2. 每條教訓一行一條，格式：`<情境> → <錯在哪> → <下次的具體做法>`
  3. 寫入 STATE.md `lessons` ＋ `LESSONS.md`；**只提案不擅自改**規則。
- **產出**：更新後的 STATE.md、LESSONS.md。

### 5.8 `onestack-guard` — 安全閘門（隨時）

- **定位**：破壞性操作的分級攔截、編輯範圍鎖定、第三方安裝前審查。
- **破壞性操作分級**：
  - **硬擋（一律拒絕）**：遞歸刪根目錄／家目錄、對預設分支 force-push、`DROP DATABASE`——不執行，無例外
  - **高（需明確同意）**：`rm -rf` 指定目錄、`git reset --hard`、`git push --force`（非預設分支）、刪資料表、覆寫未備份檔案——列出**將失去什麼**，口頭確認後才執行
  - **中（提醒後執行）**：大量批次修改、`Remove-Item -Recurse`、停背景程序——一句話警告＋先確認 git 保護網
- **範圍鎖定（freeze）**：使用者說「鎖定／只准動 X 目錄」→ 寫入 STATE.md `scope_lock`，之後所有編輯只允許該目錄；解鎖需使用者明說。
- **第三方審查（vet）**：安裝任何外部 skill、plugin、MCP server 前，只讀檢查並回報風險。

### 5.9 `onestack-handoff` — 續命交接（隨時）

- **定位**：context 或用量配額快耗盡時，把 session 狀態完整落地，讓下個 session 無縫接續。
- **觸發時機**：context 用量約 90%；用量配額窗口（5 小時／週）約 90%；使用者說「存檔」「交接」「快沒了」；session 非正常結束前（能寫就寫）。
- **流程**：
  1. **先落地，再交接**：`git status`——已完成的完整工作 commit（不完整的標 `WIP:` commit，別留在 working tree 冒險）；確認沒有未保存檔案、沒有跑一半的背景程序。
  2. **寫 `HANDOFF.md`**（專案根目錄，覆寫舊版）：記錄做到哪、下一步、關鍵決策與坑，讓下個 session 精確恢復。

### 5.10 `onestack` — 入口／路由技能

- **定位**：整個技能包的路由器與規則書。
- **職責**：載入時讀 STATE.md（不存在就依模板建立）、依路由表把需求分派到正確階段、宣導四條鐵律與典型流程。
- **何時用**：不確定該用哪個 onestack 技能時，或任何非平凡開發任務的起點。

## 6. 四條鐵律

![四條鐵律插圖](../images/fig4-rules.png)

1. **證據優於宣告** — 沒親眼跑過的測試，不准說「完成」。
2. **TDD 預設開** — 原型模式須在 STATE.md 寫 `mode: prototype` 並附過期條件（最多 3 個任務，到期回歸 TDD）。
3. **狀態不落地就等於沒做** — 每階段結束更新 STATE.md 的 `phase` 與 `decisions`。
4. **破壞性操作先過 guard** — `rm -rf`、force-push、`DROP TABLE`、`git reset --hard` 一律先載入 `onestack-guard`。

## 7. 怎麼用（三種觸發方式）

### 7.1 自然語言觸發（最簡單）

直接對 AI 說話即可，技能會依情境自動載入：

- 「幫我做一個 XX 功能」→ 載入 `onestack-think`
- 「把這個需求拆成任務」→ `onestack-plan`
- 「審查這個 diff」→ `onestack-review`
- 「可以發 PR 了」→ `onestack-ship`
- 「快沒 context 了」→ `onestack-handoff`

### 7.2 明確指定技能

- 用說的：「載入 onestack-plan 幫我規劃」
- 用指令：輸入斜線指令 `/onestack-plan`（其餘技能同理）

### 7.3 實戰節奏範例

```text
你：幫我做一個「匯出 CSV」功能
AI：（載入 onestack-think）六個強迫式問題逐一問 → 產出 docs/design.md
你：需求沒問題
AI：（載入 onestack-plan）拆成 7 個 2–5 分鐘任務 → docs/plan.md
AI：（載入 onestack-build）任務 1：先寫失敗的測試 → GREEN → 通過
AI：（載入 onestack-review）[AUTO-FIXED] #1 …（附 file:line）
AI：（載入 onestack-qa）開真實瀏覽器實測，截圖與 console 存證
你：可以發了
AI：（載入 onestack-ship）Tests: 12/12 → 證據開頭 → 開 PR → merge
AI：（載入 onestack-retro）教訓寫入 STATE.md 與 LESSONS.md
```

## 8. 附錄

- **技能源碼**：`~/.config/opencode/skills/onestack*/SKILL.md`
- **本資料夾**：
  - `README.md` — 資料夾索引與快速摘要
  - `OneStack-完整指南.md` — 本文件（Markdown 版）
  - `OneStack-完整指南.docx` — 圖文並茂 Word 版
  - `images/` — 全部插圖（封面＋4 張圖解）
  - `tools/md2docx.py` — Markdown 轉 Word 腳本（可重新生成）
  - `tools/make_diagrams.py` — 插圖產生腳本（可重新生成）

---

*本文件由 OneStack 技能包（`onestack` ＋ 9 個 `onestack-*` 子技能）的 SKILL.md 彙整而成。*
