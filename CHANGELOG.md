# Changelog / 更新日誌

所有關於 `onestack-team` 的重要變更與協調規範升級皆記錄於此。

---

## [v1.1.0] - 2026-12-03

### Added & Improved（融合 SpaceX `pstack` 工程實戰哲學）
- **新增鋼鐵法則｜行為級驗收（Test Behavior, Not Implementation）**：對齊 `cursor/plugins/pstack`，強調驗證真實交付行為與 Setup 環境快取（`check_env.py`）。
- **新增鋼鐵法則｜確定性閘門優先於文字規範（Lint / Verify Gate > Prose）**：反覆出現的錯誤不再只靠文字提醒，強制要求固化為可執行的 Lint 規則、型別檢查或 `verify_*.py` 腳本（失敗即回傳非 0 阻擋進入下一階段）。
- **新增鋼鐵法則｜讓正確的路成為最短的路（Codebase as Memory）**：透過封裝共用腳本／介面與「劇本順序＋技能延遲載入」，大幅減少上下文噪音與重工。
