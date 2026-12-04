# Session｜2026-12-04｜重裝 test-case-preparation

## 做了甚麼

1. 用戶提供本機 `Downloads/pm-skills/test-case-preparation`；Cloud VM 無該路徑，改自 Melessa git（刪除前 commit `8eff94c`，即 `77627fe^`）還原 **v1.1.0**
2. 真源：`02_Knowledge_Base/skills/test-case-preparation/`（`SKILL.md` + `references/` 五份）
3. 本機／VM symlink：`~/.cursor/skills/test-case-preparation` → Melessa 真源
4. Cloud user store：`/cursor/stores/user/skills/test-case-preparation/`（複本，供 Cloud Agent 載入）
5. Sasa 路由：`AGENTS.md` #19、`BRAIN.md`、`TOOLS.md`、`MEMORY.md`、`LOG.md`、`TASKS.md`、`Latest_State.md`、`skills/README.md`
6. **不**加入 `sync/uiux-skills-manifest.json`（延續 2026-12-03 決策：QA／設計師下游不發此 skill；只 Melessa 自用）

## 未完成／待 Melessa

- （可選）若要設計師／UIUX-Skills 也有，再加回 manifest
- （可選）重裝 `standardized-technical-prd`／`user-story-journey-mapper`（skill metadata 仍引用它們；目前 PRD 走 `hktvmall-pm-spec`）
- 本機 Cursor：pull 後跑 `bash 02_Knowledge_Base/skills/setup-symlinks.sh`（或新開 Agent chat）

## 下次由哪裡開始

- 講「幫呢份 PRD 寫 test plan／test cases／sanity／PAT」→ 讀 `test-case-preparation`，Phase 0–8；草稿先審再 publish Confluence
