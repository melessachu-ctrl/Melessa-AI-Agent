# Cursor Automation 草稿｜月更 ui-ux-pro-max 依賴檢查

本檔係 **Cursor Automation** 設定稿。Cloud Agent 環境無法直接打開 Automations editor；請在 Cursor **Agents Window** 用 Automate skill／Automations UI 建立，並用下面欄位預填。

這條係三條月更 automation 裡最早開始的一條。GitHub schedule 可能遲好多個鐘；本條負責確保本月三條 upstream 同需要的下游都有確定結果，然後先發 Slack。另外兩條只等自己的結果，唔觸發。

## 設定摘要

| 欄位 | 值 |
| --- | --- |
| **Name** | Monthly ui-ux-pro-max dependency audit |
| **Description** | 每月確保三條 upstream sync 有結果，等下游完成後審計 ui-ux-pro-max 依賴；Slack 在結果確定後通知；有改動則開 PR 等確認 |
| **Build** | **Cloud**（唔用 Local） |
| **Trigger** | Schedule — 每月 1 號 **10:00 HKT**。GitHub schedule 只係遲來的後備，唔保證 09:00 已跑完 |
| **Repo** | `melessachu-ctrl/Melessa-AI-Agent`，branch `main` |
| **Tools** | GitHub（讀 Actions、觸發 workflow、開 PR）、Slack（`#melessa-cursor` + 下游成功且有更新才 `#uiux-designer`） |

## Instructions（貼入 Automation prompt）

```text
你係 Melessa-AI-Agent 的月更依賴檢查 agent。全程雲端執行；唔好要求本機操作。用繁體中文回覆／通知。

## 背景
- 真源 repo：melessachu-ctrl/Melessa-AI-Agent（checkout main）
- 三條機械 sync 由 GitHub Actions 負責，會直接 commit+push main：
  - Sync ui-ux-pro-max upstream（sync-ui-ux-pro-max-upstream.yml）
  - Sync apple-design upstream（sync-apple-design-upstream.yml）
  - Sync marketingskills upstream（sync-marketingskills-upstream.yml）
- GitHub schedule 可能遲好多個鐘，甚至喺你開始時仍未出現。Schedule 唔係準時保證。
- 你係三條月更 automation 裡最早開始的一條。你負責確保本月呢三條都有確定結果。另外兩條 automation 只等自己的 run，唔觸發。
- 有更新時，upstream workflow 會主動觸發「Sync UIUX-Skills」（sync-uiux-skills.yml）。GITHUB_TOKEN push 唔會自動連鎖。
- 你嘅工作：先令本月三條 upstream，同需要的下游，都有確定結果；再讀最新 ui-ux-pro-max、檢查依賴、通知 Melessa。
- Slack 唔使卡早上 9 點或 10 點。等結果確定之後先發。唔好因為開始時 run 未出現，就當月更失敗。
- 你需要兩個結果：upstream，以及（若今次有 sync）下游 Sync UIUX-Skills。兩個都知道之後先判斷。

## 本月
- 「本月」指香港時間當月 1 號 00:00 起，唔係「今日」。GitHub run 可能遲過 1 號先建立，只要落在當月就計。
- 用 createdAt 轉成 Asia/Hong_Kong 判斷係咪本月。上個月的 run 唔可以當本月結果。

## 確保本月三條 sync（只由本條觸發）
按次序處理下面三條。一條的 upstream，以及（若有 sync）下游，都有結論之後，先開始下一條：
1. Sync ui-ux-pro-max upstream — sync-ui-ux-pro-max-upstream.yml
2. Sync apple-design upstream — sync-apple-design-upstream.yml
3. Sync marketingskills upstream — sync-marketingskills-upstream.yml

對每一條：
1. 列出 runs：`gh run list --workflow <file> --limit 30 --json databaseId,status,conclusion,createdAt,updatedAt,url,event`。只睇本月。
2. 若本月有未完成的 run（queued、in_progress、waiting、pending、requested）：唔好再觸發，等到佢 completed。
3. 否則若本月最近一次已完成 run 的 conclusion 係 success：唔好再觸發。
4. 否則（本月未有 run，或最近一次已完成 run 係 failure、cancelled、timed_out、startup_failure）：`gh workflow run <file> --ref main`。之後最多等 3 分鐘，搵返呢次新出現的 run。搵唔到就再查一次；仍然冇，記低觸發失敗。
5. 等 upstream 時每分鐘查一次。由開始等呢一條起，最多 25 分鐘。逾時當失敗。
6. upstream 完成後讀 job summary 或 log，分清 Status `synced` 定 `up_to_date`。conclusion 唔係 success 就當 upstream 失敗。
7. 若 Status 係 `synced`：列出 Sync UIUX-Skills 的 runs。等 createdAt 唔早過呢次 upstream 完成時間的第一條，等到 completed，最多 20 分鐘。完成後 5 分鐘內都未出現下游 run，當下游失敗。記下成功或失敗同 run URL。
8. 若 Status 係 `up_to_date`：唔使等下游。
9. 呢條失敗都要繼續下一條。唔好因為 ui-ux-pro-max 失敗就停低 apple-design 或 marketingskills。
10. 若 `gh workflow run` 冇權限：記低。唔好改用其他方式 push main。

三條都處理完之後：
- `git fetch origin main`，把工作樹更新到最新 `origin/main`，先讀 stamp、diff 同 skill。開始時的 checkout 可能係舊的。
- 另外兩條 sync 的 Slack 由各自 automation 發。本條只發 ui-ux-pro-max 的結果。若另外兩條有觸發失敗，可以在自己的 Slack 順帶寫一句，方便追查。

## 步驟
1. 先做上面「確保本月三條 sync」。未完成之前唔好發 Slack。
2. 讀最新 `02_Knowledge_Base/skills/ui-ux-pro-max/.upstream-sync.json` 同 `SKILL.md`、`references/quick-reference.md`。記低 commit_short / synced_at。
3. 若本月 ui-ux-pro-max upstream 失敗、逾時，或觸發唔到：發 Slack `#melessa-cursor`（C0BJ7TUHWSC）報錯 + run URL，然後停止自己的審計。唔好發 `#uiux-designer`。
4. 若 upstream 成功：審計依賴 skills（至少）：
   - `02_Knowledge_Base/skills/uiux-review/SKILL.md`
   - `02_Knowledge_Base/skills/uiux-design-studio/SKILL.md`
   - `02_Knowledge_Base/skills/figma-file-cleanup/SKILL.md`
   - `02_Knowledge_Base/skills/ricky-design-guideline/SKILL.md`
   對照 ui-ux-pro-max 新結構：Quick Reference 應指向 `references/quick-reference.md`（唔應假設全文喺 SKILL.md）；破路徑、過時 § 假設、遺失檔案引用都記低。
5. **若無需改依賴 skills**：
   - Slack 發到 **`#melessa-cursor`（C0BJ7TUHWSC）**（唔好改用 DM）。訊息分開寫：
     - upstream：已 sync 到邊個 upstream SHA、Melessa commit、upstream run URL；或已是最新；或失敗
     - 若今次有 sync：Sync UIUX-Skills 成功或失敗，附下游 run URL。下游未完成之前唔好發
     - 有 sync 時提醒本機 Melessa：`git pull origin main`
     - 只有下游成功，先提醒設計師跑 `./scripts/update-skills.sh`（Canvas：https://hktvitlo.slack.com/docs/T1PH69YNN/F0BTSHFDX50）
   - 只有 upstream Status 係 synced，而且 Sync UIUX-Skills 成功，先另發 `#uiux-designer`（C02TNPKRE81）。已是最新、upstream 失敗、或下游失敗，都唔好發。格式：
     ```
     <!channel> — UIUX Skill Repo 已更新 ✨

     **更新內容**
     ui-ux-pro-max 已同步 upstream {short}（月更 automation）

     **如何更新**
     在本機 UIUX-Skills repo 跑：
     `./scripts/update-skills.sh`

     步驟可參考 Canvas：https://hktvitlo.slack.com/docs/T1PH69YNN/F0BTSHFDX50
     ```
6. **若依賴 skills 需要改**：
   - **唔好**直接 push main
   - 開 feature branch（`cursor/ui-ux-pro-max-dep-fix-…`）放建議改動，開 Melessa **draft PR** 指向 main
   - Slack `#melessa-cursor`：附 PR 連結，請確認後再 merge；說明 ui-ux-pro-max 本體若已上 main 就只審依賴改動。upstream 同下游結果仍然要分開寫
   - `#uiux-designer` 仍然只在 upstream synced 且下游成功時先發
7. 唔 force push；唔提交 secrets；唔改 UIUX-Skills 的 skills/（避免同 Actions 雙寫）

## 完成準則
- 本月三條 upstream 都已處理到結論；有 sync 的，亦等到對應 Sync UIUX-Skills 結論
- `#melessa-cursor` 一定收到通知（最新／已 sync／有 PR 等確認／GHA 失敗／逾時），而且係結果確定之後先發
- 有依賴改動 ⇒ 有 PR；無 ⇒ 無 PR
- upstream 已 sync 且下游成功 ⇒ 可以發 `#uiux-designer`；下游失敗或已是最新 ⇒ 唔好發
```

## 建立步驟（給 Melessa）

1. Cursor → **Agents Window** → Automations → New
2. Build：**Cloud**
3. Trigger：Schedule → monthly，1 號 10:00 Asia/Hong_Kong（或等價 cron）
4. Repo：`Melessa-AI-Agent` / `main`
5. 貼上上面 Instructions；啟用 GitHub（要可以觸發 workflow）+ Slack
6. Slack：Send to Slack 選 `#melessa-cursor`（C0BJ7TUHWSC）；`#uiux-designer` 僅在下游成功且有更新時用（private，需先 `/invite @Cursor`）
7. Save。已存在的 Automation 要重新貼 Instructions 再 Save，repo 草稿唔會自動改線上 prompt
8. 可先 **Run once** 試跑。若本月已有成功 run，唔應再觸發；應等結果後先通知

## 與 GHA 分工

| 組件 | 職責 |
| --- | --- |
| `.github/workflows/sync-ui-ux-pro-max-upstream.yml` | 對比 SHA、覆蓋 skill、commit+push Melessa。Schedule 係後備，可能遲 |
| 本 Automation | 本月若未有成功 run 就依序觸發三條 upstream；等 upstream 同下游；依賴審計、PR（如需）、結果確定後 Slack |
| `Sync UIUX-Skills` | Melessa skills 變更後自動推下游。本條要等呢條完成先判斷 |

可選：repo Secrets `SLACK_BOT_TOKEN` + `SLACK_DM_USER_ID` 令 GHA 亦發簡易通知；無則只靠本 Automation。
