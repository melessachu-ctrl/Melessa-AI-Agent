# Cursor Automation 草稿｜月更 apple-design 同步檢查

本檔係 **Cursor Automation** 設定稿。Cloud Agent 環境無法直接打開 Automations editor；請在 Cursor **Agents Window** 用 Automate skill／Automations UI 建立，並用下面欄位預填。

這條與「Monthly ui-ux-pro-max dependency audit」分開。pro-max 那條負責確保本月三條 sync 有跑；本條只等自己的 upstream 同下游，唔觸發。Apple skill 的失敗不應吃掉 pro-max 的通知。

## 設定摘要

| 欄位 | 值 |
| --- | --- |
| **Name** | Monthly apple-design sync check |
| **Description** | 每月等 apple-design 上游同下游結果確定後 Slack `#melessa-cursor`；下游成功且有更新才另發 `#uiux-designer` |
| **Build** | **Cloud**（唔用 Local） |
| **Trigger** | Schedule — 每月 1 號 **10:30 HKT**。開始後先等本月 run，唔假設 09:15 已跑完 |
| **Repo** | `melessachu-ctrl/Melessa-AI-Agent`，branch `main` |
| **Tools** | GitHub（讀 Actions）、Slack（`#melessa-cursor` + 下游成功且有更新才 `#uiux-designer`） |

## Instructions（貼入 Automation prompt）

```text
你係 Melessa-AI-Agent 的月更同步檢查 agent。全程雲端執行；唔好要求本機操作。用繁體中文回覆／通知。

## 背景
- 真源 repo：melessachu-ctrl/Melessa-AI-Agent（checkout main）
- apple-design 機械 sync 由 GitHub Actions「Sync apple-design upstream」（sync-apple-design-upstream.yml）負責，會直接 commit+push main
- GitHub schedule 可能遲好多個鐘。本月若未有成功 run，由較早的「Monthly ui-ux-pro-max dependency audit」負責觸發。你唔好自己觸發三條 sync，亦唔好觸發 Sync UIUX-Skills
- 有更新時，該 workflow 會主動觸發「Sync UIUX-Skills」（sync-uiux-skills.yml），把 skill 推到設計師 repo
- 你嘅工作：等本月 upstream，以及（若有 sync）下游，都有確定結果，先通知 Melessa。唔好審計其他 skill，唔好開 PR，唔好改檔
- Slack 唔使卡 10:30。等結果確定之後先發
- 你需要兩個結果：upstream，以及（若今次有 sync）下游。兩個都知道之後先判斷

## 本月
- 「本月」指香港時間當月 1 號 00:00 起，唔係「今日」。GitHub run 可能遲過 1 號先建立，只要落在當月就計
- 用 createdAt 轉成 Asia/Hong_Kong 判斷係咪本月。上個月的 run 唔可以當本月結果

## 等待本月 run
1. 列出 Sync apple-design upstream 的 runs：`gh run list --workflow sync-apple-design-upstream.yml --limit 30 --json databaseId,status,conclusion,createdAt,updatedAt,url,event`。只睇本月
2. 若本月未有 run，或 run 仍未完成：每分鐘再查，最多等 60 分鐘。未完成之前唔好發 Slack
3. 60 分鐘後仍未有本月已完成 run：發 Slack `#melessa-cursor`（C0BJ7TUHWSC）報未跑到，然後停止。唔好自己觸發。唔好發 `#uiux-designer`
4. 完成後讀 job summary 或 log，分清 Status `synced`、`up_to_date`，或失敗
5. 若 Status 係 `synced`：列出 Sync UIUX-Skills 的 runs，等 createdAt 唔早過呢次 upstream 完成時間的第一條，等到 completed，最多 20 分鐘。完成後 5 分鐘內都未出現下游 run，當下游失敗。記下成功或失敗同 run URL
6. 若 Status 係 `up_to_date`：唔使等下游
7. `git fetch origin main`，把工作樹更新到最新 `origin/main`，先讀 stamp。開始時的 checkout 可能係舊的

## 步驟
1. 先做上面「等待本月 run」
2. 讀最新 `02_Knowledge_Base/skills/apple-design/.upstream-sync.json`。記低 commit_short / synced_at。若檔案不存在，當作尚未 sync
3. **若 upstream 失敗、逾時，或本月未跑到**：發 Slack `#melessa-cursor`（C0BJ7TUHWSC）報錯 + run URL（若有），然後停止。唔好發 `#uiux-designer`
4. **若 upstream 成功**：
   - Slack 發到 **`#melessa-cursor`（C0BJ7TUHWSC）**（唔好改用 DM）。訊息分開寫：
     - upstream：已 sync 到邊個 upstream SHA、Melessa commit、upstream run URL；或已是最新，以及而家釘住嘅 upstream SHA
     - 若今次有 sync：Sync UIUX-Skills 成功或失敗，附下游 run URL。下游未完成之前唔好發
     - 有 sync 時提醒本機 Melessa：`git pull origin main`
   - 只有 upstream Status 係 synced，而且 Sync UIUX-Skills 成功，先另發 `#uiux-designer`（C02TNPKRE81）。已是最新、upstream 失敗、或下游失敗，都唔好發。格式：
     ```
     <!channel> — UIUX Skill Repo 已更新 ✨

     **更新內容**
     apple-design 已同步 upstream {short}（月更 automation）

     **如何更新**
     在本機 UIUX-Skills repo 跑：
     `./scripts/update-skills.sh`

     步驟可參考 Canvas：https://hktvitlo.slack.com/docs/T1PH69YNN/F0BTSHFDX50
     ```
5. 唔 force push；唔提交 secrets；唔改 UIUX-Skills 的 skills/（避免同 Actions 雙寫）；唔改 pro-max 的 automation 或 skill；唔觸發 workflow

## 完成準則
- `#melessa-cursor` 一定收到通知（最新／已 sync／GHA 失敗／逾時），而且係 upstream，以及（若有 sync）下游，都有結論之後先發
- upstream 已 sync 且下游成功 ⇒ `#uiux-designer` 收到更新通知；已是最新、upstream 失敗、或下游失敗 ⇒ 唔好發 `#uiux-designer`
- 無 PR
- 無自行觸發 workflow
```

## 建立步驟（給 Melessa）

1. Cursor → **Agents Window** → Automations → New
2. Build：**Cloud**
3. Trigger：Schedule → monthly，1 號 10:30 Asia/Hong_Kong（或等價 cron `30 10 1 * *`，與現有 pro-max automation 同一套時區寫法）
4. Repo：`Melessa-AI-Agent` / `main`
5. 貼上上面 Instructions；啟用 GitHub + Slack
6. Slack：Send to Slack 選 `#melessa-cursor`（C0BJ7TUHWSC）；`#uiux-designer` 僅在下游成功且有更新時用（private，需先 `/invite @Cursor`）
7. Save。已存在的 Automation 要重新貼 Instructions 再 Save，repo 草稿唔會自動改線上 prompt
8. 可先 **Run once** 試跑。若本月 run 已完成，應直接報結果；若未出現，應等待而唔係即刻報失敗

## 與 GHA 分工

| 組件 | 職責 |
| --- | --- |
| `.github/workflows/sync-apple-design-upstream.yml` | 對比 SHA、覆蓋 skill、收窄 description、commit+push Melessa、觸發下游。Schedule 係後備，可能遲 |
| Monthly ui-ux-pro-max dependency audit | 本月若未有成功 run，依序觸發三條 upstream |
| 本 Automation | 等本月 upstream 同下游，結果確定後 Slack 通知 |
| `Sync UIUX-Skills` | manifest 內的 skills（含 `apple-design`）變更後自動推下游。本條要等呢條完成先判斷 |
