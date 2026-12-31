# UIUX-Skills 下游同步 ＋ ui-ux-pro-max／apple-design／marketingskills 月更

Melessa 為 skill 內容真源；[`uiux-skills-manifest.json`](uiux-skills-manifest.json) 定義要同步到 [UIUX-Skills](https://github.com/melessachu-ctrl/UIUX-Skills) 的清單。

## 自動同步（下游 UIUX-Skills）

Push 到 `main` 且變更 `02_Knowledge_Base/skills/**`、manifest 或 workflow 時，GitHub Actions 會執行 [`.github/workflows/sync-uiux-skills.yml`](../.github/workflows/sync-uiux-skills.yml)。

轉換檢查用的 `cro`、`offers`、`copywriting`、`copy-editing` 在 manifest 內，會跟 `uiux-design-studio`、`uiux-review` 一起同步。工作室只在轉換型畫面讀它們。網店用的其餘 marketing skills（`emails`、`sms`、`ads` 等）留在 Melessa，不進 UIUX-Skills。

## 月更：ui-ux-pro-max upstream（雲端）

每月對比 [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) 的 `main`，與 Melessa 真源 stamp：

[`02_Knowledge_Base/skills/ui-ux-pro-max/.upstream-sync.json`](../02_Knowledge_Base/skills/ui-ux-pro-max/.upstream-sync.json)

| 組件 | 職責 |
| --- | --- |
| [`sync-ui-ux-pro-max-upstream.sh`](sync-ui-ux-pro-max-upstream.sh) | 對比 SHA；落後則覆蓋 skill + 寫 stamp |
| [`.github/workflows/sync-ui-ux-pro-max-upstream.yml`](../.github/workflows/sync-ui-ux-pro-max-upstream.yml) | 每月 1 號 ~09:00 HKT cron（後備，可能遲）+ 手動 `workflow_dispatch`；落後則 **commit + push Melessa `main`** |
| [`cursor-automation-ui-ux-pro-max-monthly.md`](cursor-automation-ui-ux-pro-max-monthly.md) | Cursor Automation（**Cloud**）草稿：確保本月三條 upstream 有結果、等下游、依賴 skill 審計、開 PR（如需）、結果確定後 Slack `#melessa-cursor` |
| [`notify-ui-ux-pro-max-slack.py`](notify-ui-ux-pro-max-slack.py) | 可選：GHA 用 Slack bot 發簡易通知 |

GitHub schedule 可能遲好多個鐘，唔當作準時保證。每月要確定的結果，由最早的 Cursor Automation（1 號 10:00 HKT，「Monthly ui-ux-pro-max dependency audit」）負責：本月（香港時間）若某條 upstream 未有成功 run，就依序觸發 ui-ux-pro-max → apple-design → marketingskills。每條等到完成；若 status 係 synced，再等其後的 Sync UIUX-Skills。另外兩條 automation 只等自己的 upstream 同下游，唔觸發。Slack 在這兩個結果都知道之後先發，唔使卡早上 9 點。

流程：

1. 最早的 Cursor Automation 查本月三條 upstream。已有成功 run 就唔再觸發；仍在跑就等；未有或上次失敗就 `workflow_dispatch`
2. GHA 跑對應 sync 腳本
3. 已是最新 → 結束（Automation 稍後報「已是最新」）
4. 有更新 → commit/push Melessa → workflow **顯式** `gh workflow run sync-uiux-skills.yml`（`GITHUB_TOKEN` push 唔會自動連鎖其他 workflow）
5. Automation 等到 upstream 同下游都有結論，再審計 `uiux-review`／`uiux-design-studio`／`figma-file-cleanup`／`ricky-design-guideline`；要改則開 **draft PR** 等 Melessa 確認，唔直接 push 依賴改動
6. `#uiux-designer` 只在 upstream 已 sync 且下游成功時先發

### 本機提醒（通知文案固定）

Sync 成功後：

```bash
# Melessa（本機）
git pull origin main

# UIUX-Skills（設計師）
./scripts/update-skills.sh
```

唔好在 Melessa 本機手動改 `UIUX-Skills/skills/`（避免同 Actions 雙寫）。

### 手動試跑

```bash
# 只對比／sync 工作樹（exit 0=已最新；10=已覆蓋待 commit）
bash sync/sync-ui-ux-pro-max-upstream.sh .

# 或 GitHub → Actions → Sync ui-ux-pro-max upstream → Run workflow
```

## 月更：apple-design upstream（雲端）

每月對比 [dickwu/apple-design-skill](https://github.com/dickwu/apple-design-skill) 的 `main`，與 Melessa 真源 stamp：

[`02_Knowledge_Base/skills/apple-design/.upstream-sync.json`](../02_Knowledge_Base/skills/apple-design/.upstream-sync.json)

與 ui-ux-pro-max **分開**一條，避免一邊失敗吃掉另一邊的通知。

| 組件 | 職責 |
| --- | --- |
| [`sync-apple-design-upstream.sh`](sync-apple-design-upstream.sh) | 對比 SHA；落後則覆蓋 skill、用 [`apple-design-description.txt`](apple-design-description.txt) 收窄 description、寫 stamp |
| [`.github/workflows/sync-apple-design-upstream.yml`](../.github/workflows/sync-apple-design-upstream.yml) | 每月 1 號 ~09:15 HKT cron（後備，可能遲）+ 手動 `workflow_dispatch`；落後則 **commit + push Melessa `main`**，並顯式觸發 Sync UIUX-Skills |
| [`cursor-automation-apple-design-monthly.md`](cursor-automation-apple-design-monthly.md) | Cursor Automation（**Cloud**）草稿：等本月 upstream 同下游；結果確定後 Slack `#melessa-cursor`；下游成功且有更新才 `#uiux-designer`。本條唔觸發 |

`apple-design` 在 manifest 內。App 設計或評審只有碰到 Apple 原生功能才讀它；description 在每次 sync 後收窄，避免「review my design」被自動載入。

```bash
bash sync/sync-apple-design-upstream.sh .
# 或 GitHub → Actions → Sync apple-design upstream → Run workflow
```

## 月更：marketingskills upstream（雲端）

每月對比 [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) 的 `main`。12 個 skill 共用同一個上游 commit，stamp 在各自的 `.upstream-sync.json`。

| 組件 | 職責 |
| --- | --- |
| [`sync-marketingskills-upstream.sh`](sync-marketingskills-upstream.sh) | 對比 SHA；任一 stamp 落後或彼此不一致就覆蓋 12 個 skill 並寫 stamp |
| [`.github/workflows/sync-marketingskills-upstream.yml`](../.github/workflows/sync-marketingskills-upstream.yml) | 每月 1 號 ~09:30 HKT cron（後備，可能遲）+ 手動 `workflow_dispatch`；落後則 **commit + push Melessa `main`**，並顯式觸發 Sync UIUX-Skills |
| [`cursor-automation-marketingskills-monthly.md`](cursor-automation-marketingskills-monthly.md) | Cursor Automation（**Cloud**）草稿：等本月 upstream 同下游；對 `uiux-design-studio`／`uiux-review`；要改則開 draft PR；結果確定後 Slack `#melessa-cursor`；4 個正文有變且下游成功才 `#uiux-designer`。本條唔觸發 |

覆蓋範圍：`product-marketing`、`cro`、`copywriting`、`copy-editing`、`offers`、`emails`、`sms`、`ads`、`ad-creative`、`seo-audit`、`social`、`influencer-marketing`。上游若刪走其中一個 `SKILL.md`，腳本失敗並保留本機檔。

設計師只收到 manifest 內的 `cro`、`offers`、`copywriting`、`copy-editing`。其餘 8 個留在 Melessa。`uiux-design-studio` 與 `uiux-review` 的流程文字不會被 GHA 覆蓋；上游改了檢查名稱時，由上面的 Cursor Automation 對這兩份，要改就開 draft PR。

```bash
bash sync/sync-marketingskills-upstream.sh .
# 或 GitHub → Actions → Sync marketingskills upstream → Run workflow
```

### Secrets（可選）

在 Melessa repo → Settings → Secrets and variables → Actions：

| Secret | 說明 |
| --- | --- |
| `ALL_GIT_REPO` | GitHub PAT，對 `melessachu-ctrl/UIUX-Skills` 有 Contents Read and write（下游 sync 必備） |
| `SLACK_BOT_TOKEN` | （可選）GHA 簡易 DM |
| `SLACK_DM_USER_ID` | （可選）Melessa 的 Slack user id（`U…`） |

無 Slack secrets 時，依賴檢查與通知靠 Cursor Automation（見草稿檔）。

## 設定 Secret（下游 sync，一次性）

在 Melessa repo → Settings → Secrets and variables → Actions：

| Secret | 說明 |
| --- | --- |
| `ALL_GIT_REPO` | GitHub PAT，對 `melessachu-ctrl/UIUX-Skills` 有 Contents Read and write |

建議使用 fine-grained token，僅授權 UIUX-Skills repo。

## 手動補跑下游

GitHub → Actions → **Sync UIUX-Skills** → Run workflow。

## Cursor Rules（雙軌）

真源在 `sync/cursor-rules/`，**只維護 `.mdc`**（Cursor Project Rules）。Sync 時會寫到 UIUX-Skills `rules/`：

| 下游檔 | 用途 |
| --- | --- |
| `*.mdc` | Cursor 用。同步時再鏈到 `.cursor/rules/<name>.mdc`，開 UIUX-Skills 即自動套用 |
| `*.md` | 由對應 `.mdc` **同內容產生**，供 Claude Code 的 `.claude/rules/` 使用 |

不必在 Melessa 另存一份 `.md`；腳本會在同步時自動寫出。之後改 `.mdc` 再 push，下游雙軌會一起更新，無需在 UIUX-Skills 再手工 `export-rules-md.sh`。

開著 **別的專案** 用 Cursor 時，這些 rule 不會跟著走，仍要 `cp rules/*.mdc ~/.cursor/rules/`。`.cursor/rules/` 裡人手維護的檔（例如 `uiux-design-studio.mdc`）不會被這次連結覆蓋。

## Claude Code 入口（`.claude/`）

`sync-uiux-skills.sh` 在寫完 `skills/` 與 `rules/` 之後，會在 UIUX-Skills **重建**相對 symlink（每次清掉再鏈，避免 manifest 刪除後留下舊連結）：

| 下游 symlink | 指向 |
| --- | --- |
| `.claude/skills/<name>` | `../../skills/<name>`（該目錄含 `SKILL.md`） |
| `.claude/rules/<name>.md` | `../../rules/<name>.md`（只鏈 `.md`，不鏈 `.mdc`） |

Claude Code 在 UIUX-Skills **根目錄**開 session 時會自動載入：rules 每次都進上下文；skill 先載入 name 與 description，用到才讀正文。不要在 UIUX-Skills 手改 `.claude/`，下次 sync 會覆蓋。`scripts/install-skills.sh` 仍只服務 Cursor 的 `~/.cursor/skills`。
