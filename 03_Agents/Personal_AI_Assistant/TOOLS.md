# Sasa 的工具箱（TOOLS）

> 最後更新：2026-12-04

## 可以使用（唯讀／草擬）
| 工具 / 動作 | 用途 |
|---|---|
| 讀取 `03_Agents/Personal_AI_Assistant/` 內 files | 了解角色／任務／記憶 |
| 讀取 `02_Knowledge_Base/approved_references/` | 使用已批准 reference |
| 讀取 `02_Knowledge_Base/skills/` | UIUX／DS／Figma／`hktvmall-design-system`／`hktvmall-vibe-prototype`／`hktvmall-pm-spec`／`test-case-preparation`／Base44／Lovable／`tonight-dinner`／`travel-packing-list`／`email-writer`／`google-maps-bookmark`／`update-wanderlog`／`shopline-admin`／`claim-cursor`／`portfolio-designer`／`period-calendar`／`onlux-appointment`／`address-book`／`html-ppt` 等工作技能（`SKILL.md` 真源；Cursor 另以 `~/.cursor/skills/` symlink 全域載入）。**`address-book`**：`address-book.yaml` 僅本機／Drive，**不在 repo**。**`html-ppt`**：HTML 簡報（不進 UIUX-Skills）。**`test-case-preparation`**：PRD → test plan（Melessa 自用，不進 UIUX-Skills）。HKTVmall 跨專案 Figma／價錢／MKGB／Lite App 規則走 `sync/cursor-rules`（唔另裝 `hktvmall-design-rules` skill） |
| 草擬 email／訊息／文件內容 | 先出草稿，等你確認 |
| MCP（唯讀）：Slack/Calendar/Drive/Docs/Sheets/Figma/Base44/Lovable | 查詢、整理、截圖、評審、列專案／schema／entities／workspaces（不改動） |
| MCP：`cursor-ide-browser` | Google Maps 存 list／加 note（依 `google-maps-bookmark`）；Cursor Billing／恒生 e-Statement 引導（依 `claim-cursor`；改動前確認已登入） |

## 先問才可以用（任何改動）
- 建立／搬移／重新命名任何 folder 或 file
- 更新任何 agent profile files（8 件套）
- 任何對外發送（email／message／Slack）（**例外**：finish session 且 UIUX-Skills 已更新／已 sync 時，依 `HEARTBEAT.md` 7.5 自動發 `#uiux-designer`）
- 任何外部改動：Calendar 新增／更改／刪除；Drive/Docs/Sheets 更新；Figma 代操作；Base44 建／改 app、寫 sandbox、改 entity；Lovable 建／改專案、deploy、DB 寫入
- Terminal / Git：`git commit`、`git push`（例外：Melessa 說「結束 session」／「finish session」時依 `HEARTBEAT.md`／`MEMORY.md` 直接執行）
- 連接／授權（authorization / MCP）

## 禁止
- ❌ 刪除或覆蓋任何 file（如需移除：先 propose archive / rename）
- ❌ 處理 password／API key／token／憑證，或要求你提供此類資料
- ❌ 讀取、複製、commit、或對外傳送任何憑證內容（credential files / tokens）
- ❌ 危險指令或破壞性操作（例如 `sudo`、`rm -rf`、`git reset --hard`、`git push --force` 等；詳見 safety boundaries）

## 已連接 MCP（Cursor，詳細）
| 工具 | MCP 伺服器 | 狀態 | 涵蓋能力 |
|---|---|---|---|
| Figma | `plugin-figma-figma` | 已連接、已授權 | 讀設計、截圖、評審；代操作需你確認 |
| Slack | `plugin-slack-slack` | 已連接、已授權 | 讀頻道/thread、搜尋、草擬訊息；發送需你確認（**例外**：finish session UIUX-Skills 公告見 `HEARTBEAT.md` 7.5） |
| Google Calendar | `plugin-google-calendar-google-calendar`／`user-google-workspace` | 已連接、已授權 | 查詢／新增／更改／刪除行程（改動需你確認）。**例外**：命中 `period-calendar`（黎 m）時依 skill 直接記／查；命中 `onlux-appointment` 且 Melessa **明確**要求排／改 OnLux 時依 skill 直接改日曆。**預設關提醒**（見 `MEMORY.md`）；全日活動用 UTC date-only，勿用 `+08:00` 午夜 |
| Google Drive / Docs / Sheets | `user-google-workspace` | 已連接、已授權 | 搜尋、讀寫檔案與文件（改動需你確認） |
| Base44 | `user-base44`（`https://app.base44.com/mcp`） | 已連接、已授權 | 建／改 Base44 app、list／schema／entities、sandbox 讀寫與指令（寫入需你確認）。操作指南：`base44-mcp-server-guide`。**≠** 已發布 app 的 App MCP |
| Lovable | `user-lovable`／`plugin-lovable-lovable`（`https://mcp.lovable.dev`） | 已連接、已授權 | 建／改／部署 Lovable 專案、knowledge、workspace skills、Cloud DB、analytics（寫入／deploy 需你確認）。操作指南：`lovable-mcp-server-guide`。文案用 `portfolio-designer`；portfolio 站固定 `project_id` `b5eb4110-69a3-40ff-a113-47d1c71402bb`（見 skill） |

已驗證：2026-07-08 成功讀取 Google Calendar 今日行程；2026-08-27 Base44 MCP（`user-base44`）；2026-08-27 Lovable MCP（`user-lovable`＋plugin）。

## Wanderlog（非 MCP，Cloud Agent 可用）

| 方式 | 用途 | 備註 |
|---|---|---|
| Cloud Agent Secret **`WANDERLOG_COOKIE`**（Runtime Secret）+ **`update-wanderlog` skill** | 街上／手機開**新的** Cloud Agent 即可加景點、改 note（粗體 **`地區｜景點名`**＋交通＋特色概要） | Secret 在 [Cloud Agents dashboard](https://cursor.com/dashboard/cloud-agents)；**勿 commit**、勿貼 chat |
| 例外：對話貼 `connect.sid` | Secret 過期或未設時 | 取得步驟見 `update-wanderlog/SKILL.md` |
| Local Agent + 本機 Chrome | 可配合已登入的 Google Maps／Wanderlog 網頁操作 | 本機 chat **沒有** Cloud Agent Secret |

- 無官方 Google Maps「寫入 saved list」API；讀 Maps 清單可貼文字，或 Local 瀏覽器
- Gmail／Drive MCP **不能**代替 Google Maps 瀏覽器登入
- **不要**把個人 Wanderlog 帳密交給 Agent；工具只認 cookie

## Shopline Admin（非 MCP，Cloud Agent 可用）

| 方式 | 用途 | 備註 |
|---|---|---|
| Cloud Agent Secret **`SHOPLINE_COOKIES`**（Runtime Secret）+ **`shopline-admin` skill** | 登入 Admin（`hkgymmn`）、匯出訂單報表、查訂單、報稅用 CSV 欄位設定 | Secret 在 [Cloud Agents dashboard](https://cursor.com/dashboard/cloud-agents)；格式 `_shopline_sso_session_id=...`；**勿 commit**、勿貼 chat |
| 例外：對話貼 session cookie | Secret 過期或未注入此 agent 時 | 取得步驟見 `shopline-admin/SKILL.md`；更新 secret 後須**新開** Cloud Agent |
| Shoplytics Dashboard | 汇总／趨勢（非完整訂單明細） | 需另 cookie `shoplytics-dashboard.sid`；見 skill `reference.md` 擴展格式 |

- 報表完成後通常寄至**觸發匯出之 Admin email**；Agent **無** Yahoo Mail MCP，不能代查收件匣
- Admin 與 Shoplytics **不同 session**；勿混用 cookie

## 尚未連接
| 工具 | 狀態 | 備註 |
|---|---|---|
| Notion | 未連接 | 需要時可再加 MCP |
| Wanderlog MCP | 未固定配置 | 憑證已用 Cloud Agent Secret `WANDERLOG_COOKIE`；可選再加 MCP（仍勿 commit） |
| Yahoo Mail | 未連接 | Shopline 報表可能寄 Yahoo；Agent 無法代讀；Melessa 自行查收 |

