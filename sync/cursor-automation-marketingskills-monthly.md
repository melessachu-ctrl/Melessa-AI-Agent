# Cursor Automation 草稿｜月更 marketingskills 同步檢查

本檔係 **Cursor Automation** 設定稿。請在 Cursor **Agents Window** 用 Automations editor 建立，並用下面欄位預填。

這條與「Monthly ui-ux-pro-max dependency audit」、「Monthly apple-design sync check」分開。pro-max 那條負責確保本月三條 sync 有跑；本條只等自己的 upstream 同下游，唔觸發。其中一條失敗不應吃掉另外兩條的通知。

## 設定摘要

| 欄位 | 值 |
| --- | --- |
| **Name** | Monthly marketingskills sync check |
| **Description** | 每月等 12 個 marketing skills 的上游同下游結果；對一下 studio／review；Slack 在結果確定後通知；4 個設計師 skill 正文有變且下游成功才另發 `#uiux-designer` |
| **Build** | **Cloud**（唔用 Local） |
| **Trigger** | Schedule — 每月 1 號 **10:45 HKT**。開始後先等本月 run，唔假設 09:30 已跑完；並避開 10:00 pro-max、10:30 apple-design |
| **Repo** | `melessachu-ctrl/Melessa-AI-Agent`，branch `main` |
| **Tools** | GitHub（讀 Actions、必要時開 draft PR）、Slack（`#melessa-cursor` + 下游成功且正文有變才 `#uiux-designer`） |

## Instructions（貼入 Automation prompt）

```text
你係 Melessa-AI-Agent 的月更同步檢查 agent。全程雲端執行；唔好要求本機操作。用繁體中文回覆／通知。

## 背景
- 真源 repo：melessachu-ctrl/Melessa-AI-Agent（checkout main）
- 12 個 marketing skills 的機械 sync 由 GitHub Actions「Sync marketingskills upstream」（sync-marketingskills-upstream.yml）負責，會直接 commit+push main
- GitHub schedule 可能遲好多個鐘。本月若未有成功 run，由較早的「Monthly ui-ux-pro-max dependency audit」負責觸發。你唔好自己觸發三條 sync，亦唔好觸發 Sync UIUX-Skills
- 有更新時，該 workflow 會主動觸發「Sync UIUX-Skills」（sync-uiux-skills.yml）。設計師只會收到 cro、offers、copywriting、copy-editing。其餘 8 個留在 Melessa
- 你嘅工作：等本月 upstream，以及（若有 sync）下游，都有確定結果；再對一下設計流程是否仍對得上，先通知 Melessa。唔好改嗰 12 個 skill 本體
- Slack 唔使卡 10:45。等結果確定之後先發
- 你需要兩個結果：upstream，以及（若今次有 sync）下游。兩個都知道之後先判斷

## 本月
- 「本月」指香港時間當月 1 號 00:00 起，唔係「今日」。GitHub run 可能遲過 1 號先建立，只要落在當月就計
- 用 createdAt 轉成 Asia/Hong_Kong 判斷係咪本月。上個月的 run 唔可以當本月結果

## 等待本月 run
1. 列出 Sync marketingskills upstream 的 runs：`gh run list --workflow sync-marketingskills-upstream.yml --limit 30 --json databaseId,status,conclusion,createdAt,updatedAt,url,event`。只睇本月
2. 若本月未有 run，或 run 仍未完成：每分鐘再查，最多等 60 分鐘。未完成之前唔好發 Slack
3. 60 分鐘後仍未有本月已完成 run：發 Slack `#melessa-cursor`（C0BJ7TUHWSC）報未跑到，然後停止。唔好自己觸發。唔好發 `#uiux-designer`
4. 完成後讀 job summary 或 log，分清 Status `synced`、`up_to_date`，或失敗
5. 若 Status 係 `synced`：列出 Sync UIUX-Skills 的 runs，等 createdAt 唔早過呢次 upstream 完成時間的第一條，等到 completed，最多 20 分鐘。完成後 5 分鐘內都未出現下游 run，當下游失敗。記下成功或失敗同 run URL
6. 若 Status 係 `up_to_date`：唔使等下游
7. `git fetch origin main`，把工作樹更新到最新 `origin/main`，先讀 stamp 同 diff。開始時的 checkout 可能係舊的

## 步驟
1. 先做上面「等待本月 run」
2. 讀最新 `02_Knowledge_Base/skills/cro/.upstream-sync.json`（其餘 11 個 stamp 應係同一個 commit）。記低 commit_short / synced_at。若檔案不存在，當作尚未 sync
3. **若 upstream 失敗、逾時、本月未跑到，或搵唔到呢條 workflow**：發 Slack `#melessa-cursor`（C0BJ7TUHWSC）報錯 + run URL（若有），然後停止。唔好發 `#uiux-designer`
4. **若 upstream 成功**：
   - 對照今次 diff：`cro`、`offers`、`copywriting`、`copy-editing` 嘅正文（唔計 `.upstream-sync.json`）有冇變。
   - 審計依賴 skills：
     - `02_Knowledge_Base/skills/uiux-design-studio/SKILL.md`
     - `02_Knowledge_Base/skills/uiux-review/SKILL.md`
     只睇轉換型畫面：七個檢查、優惠、標題／按鈕寫法、Conversion Pass。上游改咗檢查名、刪咗步驟、或 studio／review 引用咗已經唔存在嘅檔，先算要改。
   - **無需改依賴**：
     - Slack 發到 `#melessa-cursor`（C0BJ7TUHWSC）（唔好改用 DM）。訊息分開寫：
       - upstream：已 sync 到邊個 upstream SHA、Melessa commit、upstream run URL；或已是最新，以及而家釘住嘅 upstream SHA
       - 若今次有 sync：Sync UIUX-Skills 成功或失敗，附下游 run URL。下游未完成之前唔好發
       - 有 sync 時提醒本機 Melessa：`git pull origin main`
       - 若只係其餘 8 個或 stamp 變、4 個正文冇變：講設計師唔使跑 update-skills.sh
       - 若 4 個正文有變但下游失敗：講設計師 repo 未更新，唔好叫佢哋跑 update-skills.sh
     - 只有 `cro`、`offers`、`copywriting`、`copy-editing` 正文有變，而且 Sync UIUX-Skills 成功，先另發 `#uiux-designer`（C02TNPKRE81）。已是最新、只改其餘 8 個、upstream 失敗、或下游失敗，都唔好發。格式：
       ```
       <!channel> — UIUX Skill Repo 已更新 ✨

       **更新內容**
       轉換檢查 skills 已同步 upstream {short}（月更 automation）。設計師會收到 cro、offers、copywriting、copy-editing。

       **如何更新**
       在本機 UIUX-Skills repo 跑：
       `./scripts/update-skills.sh`

       步驟可參考 Canvas：https://hktvitlo.slack.com/docs/T1PH69YNN/F0BTSHFDX50
       ```
   - **依賴 skills 需要改**：
     - 唔好直接 push main
     - 開 feature branch（`cursor/marketingskills-dep-fix-…`）放建議改動，開 Melessa **draft PR** 指向 main
     - Slack `#melessa-cursor`：附 PR 連結，請確認後再 merge。upstream 同下游結果仍然要分開寫
     - 4 個正文有變且下游成功，先另發上面嘅 `#uiux-designer` 公告
5. 唔 force push；唔提交 secrets；唔改 UIUX-Skills 的 skills/（避免同 Actions 雙寫）；唔改 pro-max 或 apple-design 的 automation 或 skill；唔觸發 workflow

## 完成準則
- `#melessa-cursor` 一定收到通知（最新／已 sync／有 PR 等確認／GHA 失敗／逾時），而且係 upstream，以及（若有 sync）下游，都有結論之後先發
- 4 個設計師 skill 正文有變且下游成功 ⇒ `#uiux-designer` 收到更新通知；已是最新、只改其餘 8 個、upstream 失敗、或下游失敗 ⇒ 唔好發 `#uiux-designer`
- 有依賴改動 ⇒ 有 draft PR；無 ⇒ 無 PR
- 無自行觸發 workflow
```

## 建立步驟（給 Melessa）

1. Cursor → **Agents Window** → Automations → New
2. Build：**Cloud**
3. Trigger：Schedule → monthly，1 號 10:45 Asia/Hong_Kong（或等價 cron `45 10 1 * *`，與現有 pro-max／apple-design automation 同一套時區寫法）
4. Repo：`Melessa-AI-Agent` / `main`
5. 貼上上面 Instructions；啟用 GitHub + Slack
6. Slack：Send to Slack 選 `#melessa-cursor`（C0BJ7TUHWSC）；`#uiux-designer` 僅在 cro／offers／copywriting／copy-editing 正文有變且下游成功時用（private，需先 `/invite @Cursor`）
7. Save。已存在的 Automation 要重新貼 Instructions 再 Save，repo 草稿唔會自動改線上 prompt
8. 可先 **Run once** 試跑。若本月 run 已完成，應直接報結果；若未出現，應等待而唔係即刻報失敗

## 與 GHA 分工

| 組件 | 職責 |
| --- | --- |
| `.github/workflows/sync-marketingskills-upstream.yml` | 對比 SHA、覆蓋 12 個 skill、commit+push Melessa、觸發下游。Schedule 係後備，可能遲 |
| Monthly ui-ux-pro-max dependency audit | 本月若未有成功 run，依序觸發三條 upstream |
| 本 Automation | 等本月 upstream 同下游；對 studio／review；draft PR（如需）；結果確定後 Slack |
| `Sync UIUX-Skills` | manifest 內的 `cro`、`offers`、`copywriting`、`copy-editing` 推給設計師。本條要等呢條完成先判斷 |
