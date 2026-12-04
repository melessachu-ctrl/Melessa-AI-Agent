# Skills（真源）

Sasa 與任何連到本 Melessa repo 的 AI 可讀的工作技能放這裡。

## Cursor 快捷入口

本機 Cursor 透過 symlink 全域載入（所有專案可用）：

`~/.cursor/skills/<skill-name>` → 本目錄下對應資料夾

改 skill 內容：直接改本 repo 內檔案即可，不必改 `~/.cursor/skills/`。

## 換電腦／重建 symlink

先 clone 或 pull 本 repo，再執行（路徑與 skill 清單會自動偵測，不用手改）：

```bash
bash 02_Knowledge_Base/skills/setup-symlinks.sh
```

或從 skills 目錄內：

```bash
bash setup-symlinks.sh
```

## 新增 skill

1. 在本目錄建立 `<skill-name>/SKILL.md`
2. 在本機執行：`bash 02_Knowledge_Base/skills/setup-symlinks.sh`（或手動 `ln -sfn "<本目錄絕對路徑>/<skill-name>" "$HOME/.cursor/skills/<skill-name>"`）
3. 更新 Sasa 的 `TOOLS.md`／`BRAIN.md`／`AGENTS.md`（若需要）

## 下游分發（UIUX-Skills）

設計師 teammate 使用的下游 repo：[melessachu-ctrl/UIUX-Skills](https://github.com/melessachu-ctrl/UIUX-Skills)

- **真源**：本目錄（Melessa）；**下游**：UIUX-Skills 的 `skills/`
- Push 到 Melessa `main` 且變更本目錄時，GitHub Actions 會自動 sync（見 [`sync/README.md`](../../sync/README.md)）
- Sync 清單定義於 [`sync/uiux-skills-manifest.json`](../../sync/uiux-skills-manifest.json)（19 個 skills + 4 個 cursor rules）。其中 `cro`、`offers`、`copywriting`、`copy-editing` 給轉換型畫面用。`hktvmall-design-system`／`hktvmall-vibe-prototype` 給 vibe code／in-repo spike（寫 UI 用 tokens + Code Token Bind Gate）。寫 spec、寫 PRD、開 Confluence feature page 用 `hktvmall-pm-spec`，這份在清單內。網店用的其餘 marketing skills（`emails`、`sms`、`ads` 等）不在清單內。跨專案 Figma／價錢／MKGB／Lite App 規則走 `sync/cursor-rules`（唔另 sync `hktvmall-design-rules` skill）
- 這 12 個 marketing skills 每月 1 號由 Actions 對 [marketingskills](https://github.com/coreyhaines31/marketingskills) 的 `main`；有差才寫進 Melessa `main`（見 [`sync/README.md`](../../sync/README.md)）
- Teammate 在 UIUX-Skills 的 skill 改動須 **PR 回 Melessa**，不可只改下游

## 私人資料 skill

- **`address-book`**：repo 只有 `SKILL.md` + `master.config.yaml`；**`address-book.yaml`** 在 Google Drive folder「Address Book Skill」，本機 cache 勿 commit（見 `address-book/README.md`）

## Melessa 自用（不進 UIUX-Skills）

- **`html-ppt`**：HTML 簡報（主題／布局／動效／演講者模式）；上游 [lewislulu/html-ppt-skill](https://github.com/lewislulu/html-ppt-skill)；見 `.upstream-sync.json`；**不**加入 `sync/uiux-skills-manifest.json`
- **`test-case-preparation`**：由 PRD 產出可執行 test plan（master + journey child pages）；2026-12-03 曾因 QA 自有測試 skill 自 UIUX-Skills 移除；2026-12-04 重裝回 Melessa 自用，**不**加入 manifest

## 不放在這裡

Cursor 內建 skills 在 `~/.cursor/skills-cursor/`，由系統管理，不要搬入本 repo。
