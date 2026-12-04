# Sasa — 長期記憶（MEMORY）

> 只記住 Melessa 明確同意我記住的內容；如需新增記憶點，我會先問你確認。

## Melessa 的偏好

- 預設使用繁體中文（除非你要求其他語言）
- 當 Melessa 說「結束 session」或「finish session」：除了寫 session／更新 `TASKS.md` 等收尾外，**自動追加一行**到 `01_Action_Center/outputs/test_logs/Workflow_Observation_Log.md`（含 **Skills** 欄：本回合用過的 skill 才填，無則留空），然後**直接 `git commit` 並 `git push` 到 Melessa-AI-Agent GitHub**（無需再另行確認一次）。仍須遵守安全：不提交 credential／敏感資料；destructive git（force push 等）永遠先問。
- **Finish session｜UIUX-Skills 下游（條件式）**：Melessa 為 UI/UX skills 真源（`02_Knowledge_Base/skills/`）；[UIUX-Skills](https://github.com/melessachu-ctrl/UIUX-Skills) 為 designer 分發包，由 Actions **Sync UIUX-Skills** 自動同步。**預設 finish session 只 push Melessa**；僅當本 session 改過 `02_Knowledge_Base/skills/**` 或 `sync/**`（或直接更新 UIUX-Skills）時，push 後確認 Actions／下游成功。勿每次 finish session 手動 push UIUX-Skills 的 `skills/`；勿在 Melessa 本機跑 `update-skills.sh`。
- **Finish session｜`#uiux-designer` 公告（條件式）**：當 update 已 sync 到 UIUX-Skills、或本 session 更新了 UIUX-Skills，在**整個 finish session 流程完成後**（含 Actions 成功）**自動**用 Slack MCP 發公告到 `#uiux-designer`（`C02TNPKRE81`），結構固定：`<!channel> — UIUX Skill Repo 已更新 ✨` → **更新內容**（今次摘要）→ **如何更新**（`./scripts/update-skills.sh` + Canvas https://hktvitlo.slack.com/docs/T1PH69YNN/F0BTSHFDX50）。參考訊息：https://hktvitlo.slack.com/archives/C02TNPKRE81/p1788494400986859。未命中條件則不發。
- **2026-08-25｜Google Calendar**：建立／新增行程時**預設關閉提醒**（`useDefault: false`、無 overrides）；**只有** Melessa 明確要求提醒時才開啟。全日活動用 UTC date-only（`YYYY-MM-DDT00:00:00Z`），勿用 `+08:00` 午夜，否則會寫成前一日。
- **2026-09-11｜黎 m／period-calendar**：講「黎 m／來月經／大姨媽」→ 在 Google Calendar 記全日 **🩸**（`colorId: 4`、不佔時間、無關提醒）；問幾時黎 m → 查日曆 🩸，不靠記憶。Skill：`period-calendar`（個人，不進 UIUX-Skills）。MEMORY／session **不列**歷次日期。
- **2026-10-11｜address-book**：親友郵寄地址（英文 lines）；本機 `address-book.yaml` cache + Google Drive folder「Address Book Skill」master；讀不到 cache 用 Drive MCP。浚 aliases 含 **Tsun**。**勿** commit YAML／勿在 chat 貼完整地址。個人 skill，不進 UIUX-Skills sync manifest。
- **2026-11-19｜html-ppt**：做 PPT／slides／pitch deck／幻燈片／演講稿 → 讀 **`html-ppt`**（真源 `02_Knowledge_Base/skills/html-ppt/`；上游 `lewislulu/html-ppt-skill`，見 `.upstream-sync.json`）。Melessa 自用，**不進** UIUX-Skills sync manifest。
- **2026-10-03｜OnLux／onlux-appointment**：EU1 已用晒；額外 **Peel**、**Jet**（面部清潔，~30 分鐘，每月至少 1 次）；**Pico** 與 **HF** 高能量相隔 ≥14 日。**預約下個月 OnLux** → Calendar 用簡稱（Peel／Exo／HF 等）+ **WhatsApp 草稿用全名**（Magic Peel、Exosome、Hifu Lifteria 等）；見 skill 對照表。個人 skill，不進 UIUX-Skills。
- **2026-08-25｜Portfolio**：寫 portfolio／作品集文案／device mockup／Lovable project details → 讀 **`portfolio-designer`** skill（真源在 `02_Knowledge_Base/skills/portfolio-designer/`）。以 Skill 承載，不做獨立 Agent；勿用 `alwaysApply` rule。
- **2026-10-20｜Portfolio Lovable 專案**：寫入 melessa-chu-design 時用固定 **`project_id` `b5eb4110-69a3-40ff-a113-47d1c71402bb`**（`[with Credit] Melessa's Portfolio Design`）；見 skill「Lovable 專案」表。勿每次 `list_projects` 猜；個人 skill，**不進** UIUX-Skills sync。Publish 僅明確要求時做。
- **2026-10-22｜Receipt Buddy**：家庭開支／收據 OCR 產品。`project_id` **`65e78316-0f7d-4004-b3e6-28d9aeac9fa5`**；Live https://receipt-buddy.lovable.app；**Portfolio 訪客試用** https://receipt-buddy.lovable.app/demo（即棄 `is_demo` household，唔影響真實家庭）。見 `lovable-mcp-server-guide`「常用專案」。
- **2026-08-27｜Base44 MCP**：Cursor 全域已接 `base44`（`https://app.base44.com/mcp`）；建／改 Base44 app、entities、sandbox → 讀 **`base44-mcp-server-guide`**。寫入操作先問。勿與「已發布 app 的 App MCP」混淆。
- **2026-08-27｜Lovable MCP**：Cursor 全域已接 `lovable`（`https://mcp.lovable.dev`）＋可裝 Lovable plugin（`/lovable-new` 等）；建／改／部署 Lovable 專案 → 讀 **`lovable-mcp-server-guide`**。寫入／deploy 先問。文案／mockup 用 **`portfolio-designer`**；明確要求寫入 portfolio 站時用 skill 內固定 project_id。

## 個人／居住

- **現居（2026-08 起）**：香港仔中心，**港富閣**（與丈夫同住）。
- **平時去港鐵**：搭 **4M 小巴** 去 **黃竹坑**，再轉 **南港島綫**（黃竹坑站）。**港鐵香港仔站現未使用**（2026-08 仍無此站）。
- **以前（與父母同住）**：炮台山，**Le Sommet 豪廷峯**。最近港鐵：**炮台山站**（港島綫）。
- **用途**：行程規劃、通勤時間估算、路線建議時，預設起點為**現居**，並用 **4M → 黃竹坑 → 港鐵** 作為預設出發模式；若 Melessa 提及「返父母家／炮台山」則改用前址。
- **不記錄**：單位樓層、門牌、業主／租約細節。

## 私人事務

### Hkgymmn 網店（家庭）
- **與 HKTVmall／Melessa 工作無關**，屬 Melessa 私人事務；討論時勿混用工作 context。
- **品牌**：Hkgymmn
- **產品**：健身奶粉、運動營養保健產品
- **平台**：Shopline（非 HKTVmall）
- **合夥人**：Melessa 丈夫 + 一位朋友（共 2 人，無員工）
- **營運地點**：香港
- **用途**：討論 Hkgymmn 店舖／報稅／營運等事時，無需每次重述以上背景。

## 健康／個人背景

- **濕疹**：不時復發、原因未明；主要在手掌／手背、膝頭後方、耳背、頸，範圍通常很小。
- **相關過敏表現**：有鼻敏感，但較少流鼻水／打噴嚏，主要是眼痕、眼紅。
- **2026-08-06 MedDx AiLergy**：295 項 IgE 篩查；總 IgE < 20 kU/L（正常）；**無任何項目達 ≥ 0.3 kUA/L 明確陽性**。邊界值（仍屬陰性／不確定）包括乳膠 Hev b 1（0.18）、蟹（0.15）等。結論：未見明確 IgE 致敏；症狀若持續仍可能屬非 IgE 機制，必要時帶報告見專科。
- **月經開始日**：Google Calendar 全日 🩸 追蹤；流程見 `period-calendar` skill。不在 MEMORY 列日期。

## 紅線

- （暫時未有個人紅線；通用安全規則見 `TOOLS.md`）

## 重要決策

- **2026-07-08**：採用 Step 5 的 Workflow 判斷原則（template → prompt → skill → agent 階梯、重複 3 次規則、DRIP、升 agent 三條件）；詳見 `BRAIN.md`
- **2026-07-08**：開始 2 週 Workflow 觀察期；日誌位置 `01_Action_Center/outputs/test_logs/Workflow_Observation_Log.md`（臨時觀察用，非正式長期記憶）
- **2026-07-15**：Sasa 會用到的工作技能真源在 `02_Knowledge_Base/skills/`；Cursor 全域快捷入口為 `~/.cursor/skills/`（symlink 指向真源）。改 skill 內容改 repo 內檔案即可；換機時依 `02_Knowledge_Base/skills/README.md` 重建 symlink。
- **2026-07-27**：之後在 `Melessa AI Agent` repo 新增每個 skill，預設都要同時做到「repo-source + `~/.cursor/skills` symlink」；若 skill 涉及觸發詞（例如一講某句就要出餐／做事），同步更新 Sasa routing（至少檢查 `AGENTS.md`、`BRAIN.md`、`TOOLS.md` 是否要補）。
- **2026-08-13**：**Wanderlog（Cloud Agent）**：用 `connect.sid` + API 改行程；**勿寫入 repo／MEMORY**。**Google Maps 網頁**：Cloud VM 難登入 Google；可改貼景點清單，或電腦 **Local Agent** 用本機 Chrome。**Cursor Agent 環境**：Local↔Cloud 主要在電腦 **Agents 視窗** Move to；手機 Remote 看不到 VM 瀏覽器。
- **2026-08-14**：Wanderlog 改行程／加景點／改 note → 讀 **`update-wanderlog`** skill；預設 note：**粗體 `地區｜景點名`** + `交通：` + `•` 特色概要。
- **2026-09-10｜Wanderlog 街上更新**：憑證存在 Cursor **Cloud Agent Secret** `WANDERLOG_COOKIE`（**Runtime Secret**），不貼 chat、不 commit。街上／手機開**新的** Cloud Agent 即可改行程。Local Agent 預設沒有此 secret。工具只認 cookie，**不要把個人帳密給 Agent**；專用協作帳號可縮小權限但仍要存 cookie。過期或登出後回家更新 Secret。Agent 先查 env 有沒有 cookie，沒有才教 DevTools。
- **2026-08-23**：Google Maps list note 預設 **`地區｜景點名`**（純文字，全形 `｜`）；交通／特色 bullet 放 Wanderlog。Maps ↔ Wanderlog 同步時標題格式應一致。詳見 `google-maps-bookmark`／`update-wanderlog` skill。
- **2026-08-21**：Cursor 公司 claim（receipt + enJoy e-statement）→ 讀 **`claim-cursor`** skill；Expense folder 為 `M:YY`（冒號）；預設上個月；folder 已有 e-statement 則不催下載；Cursor 下旬扣款通常對應恒生「下一個月約 13 日」結單（例：July claim → `13-08-YYYY`）。
- **2026-08-27**：Cursor 接入官方 **Base44 MCP**（Builder plan+、OAuth 選 workspace）；操作指南 skill `base44-mcp-server-guide`；寫入級操作與 Calendar／Figma 同級需先確認。
- **2026-08-27**：Cursor 接入官方 **Lovable MCP**（`mcp.lovable.dev`）＋ Cursor Lovable plugin；操作指南 skill `lovable-mcp-server-guide`；寫入／deploy／DB 與 Calendar／Figma／Base44 同級需先確認。
- **2026-08-26**：`claim-cursor` 擴充 eStatement **淺灰遮罩**（產出 `{Mon} eStatement Cursor.pdf`）；「我要 claim cursor／幫我 claim cursor」預設跑完整 **§1–7**；卡關須明確回報欠缺（結單／登入／Browser 等）。
- **2026-08-31**：**UIUX-Skills 模式 B（下游分發）**：skill 內容真源在 Melessa `02_Knowledge_Base/skills/`；push `main` 後 GitHub Actions 同步到 [UIUX-Skills](https://github.com/melessachu-ctrl/UIUX-Skills)。Designer 用 `./scripts/update-skills.sh` 更新；skill 改動 PR 回 Melessa，勿只改下游。Manifest／workflow 見 `sync/`。Finish session 見 `HEARTBEAT.md` step 7.4–7.5。
- **2026-09-04｜UIUX-Skills Slack 公告**：finish session 若 skills 已 sync 到 UIUX-Skills（或 UIUX-Skills 有更新），流程完成後**必須**自動發 `#uiux-designer` 公告（結構見 HEARTBEAT 7.5／參考 https://hktvitlo.slack.com/archives/C02TNPKRE81/p1788494400986859）；改「可選」為「條件式必做」。
- **2026-09-01｜UIUX Design Agent（HKTVmall）**：PM 查 Figma design 痛點 → 規劃 Hermes 同級 **read-only lookup** agent（唔做 design 決策）。實施手冊：`01_Action_Center/outputs/docs/UIUX_Design_Agent_Implementation_8_Steps.md`。Slack：`#agent-uiux-design`／`@uiux-design-agent`。PoC 路線：Melessa repo（8 件套 + `design-index/`）→ 正式 `HKTV-UIUX-Design-Agent`；skills 真源留 Melessa／UIUX-Skills。
- **2026-09-15｜Shopline Admin（Gym Master Nutrition）**：`hkgymmn` 後台 task → 讀 **`shopline-admin`** skill；Cloud Agent Secret **`SHOPLINE_COOKIES`**（Runtime Secret，格式 `_shopline_sso_session_id=...`）；Playwright 登入；匯出訂單報表預設 **訂單日期 + 日期區間**（`duringDates`）。個人 skill，不進 UIUX-Skills。報表寄 Admin email；Agent 無 Yahoo 授權。
- **2026-10-27｜Marketing Buddy／MKGB DS**：做 Marketing Buddy／MKGB 設計必須用 **Marketing Buddy DS**（`fileKey` `dR3ATshJMDaGHOG0Y3R6Ew`）；text／color 用 DS styles；icon 先 DS，冇就 Material Symbols（Rounded + Outline），色仍用 DS。規則：`marketing-buddy-ds`（`sync/cursor-rules/` → UIUX-Skills）；`uiux-design-studio` 已接閘門。Styles 可 publish 跨 file；Variables 空唔阻 publish。
- **2026-12-03｜MB Form 命名**：`Form/Select field`＝表單下拉欄；`Form/Dropdown menu`＝浮層（文字 option 或 checkbox）；勿再用獨立 Settings section/Options。見 `marketing-buddy-ds` Form 命名表。
- **2026-11-03｜轉換檢查**：`uiux-design-studio` 做 PDP、搜尋、購物車、結帳、促銷、落地頁時讀 `cro`、`offers`、`copywriting`、`copy-editing`。這 4 個進 UIUX-Skills。HKTVmall 高密度促銷、Ricky、價錢一位小數優先於 SaaS 落地頁版式。`emails`、`sms`、`ads`、`ad-creative`、`seo-audit`、`social`、`influencer-marketing`、`product-marketing` 只在 Melessa，給網店用。
- **2026-11-03｜marketingskills 月更**：12 個 marketing skills 每月 1 號 09:30 HKT 由 GitHub Action「Sync marketingskills upstream」對 upstream `main`；有差才覆蓋並 push Melessa，再觸發 Sync UIUX-Skills。設計師只收到 `cro`、`offers`、`copywriting`、`copy-editing`。Cursor Automation「Monthly marketingskills sync check」每月 1 號 10:45 讀結果、對 studio／review，通知 `#melessa-cursor`；這 4 個正文有變才 `#uiux-designer`。
- **2026-11-13｜hktv-pm-spec-writer**：當日裝入 Melessa 並進 UIUX-Skills。**2026-11-17 已取代**，見下條。`Downloads/hktv-pm-spec-writer` 仍是只寫 Figma 的舊稿，不用作真源。
- **2026-11-17｜hktvmall-pm**：當日取代 `hktv-pm-spec-writer`。同日稍後由 `pm-skills` 取代，見下條。
- **2026-11-17｜pm-skills**：當日裝入 `standardized-technical-prd`、`test-case-preparation`、`user-story-journey-mapper`。**2026-12-03 已自 UIUX-Skills／plugin 移除**；見下條。
- **2026-12-03｜hktvmall-pm-spec**：寫 spec、寫 PRD、開 Confluence feature page 用這一份。短頁、目錄、截圖、TBC、分支多才加流程圖。Jira 仍是 spec 已齊且對方要求才開。QA 測試計劃不在這份 skill。Claude `user-power@team-agent-skills` 仍有舊的 `hktv-pm-spec-writer`。
- **2026-12-04｜test-case-preparation**：重裝回 Melessa 真源（v1.1.0）＋ symlink／user store；Sasa 路由 #19。**不**進 UIUX-Skills manifest（設計師／QA 下游仍不發）。`standardized-technical-prd`／`user-story-journey-mapper` 仍未重裝。
- **2026-11-18｜spec TOC**：當日寫在 `standardized-technical-prd`。該 skill 已於 2026-12-03 移除。目錄規則現在 `hktvmall-pm-spec`：Index 用 Confluence `toc`，`maxLevel` 3，排除 Index。頁底 Related content 係 Confluence 自動推薦，唔係放子 spec link。
- **2026-11-16｜hktvmall-design-system／vibe-prototype**：寫 UI tokens／in-repo spike 兩 skill 真源在 Melessa，已進 UIUX-Skills manifest（19 skills）。來源 `HKTV/hktvmall-design` plugin。**不**把 `hktvmall-design-rules` sync 入 Melessa／UIUX-Skills——內容等同 `sync/cursor-rules`（Figma DS／價錢／MKGB／Lite App）；該 skill 只留 Claude plugin 作 rules 索引。Melessa `.gitignore` 的 `*token*` 已為 DS skill `tokens/` 開白名單。

## 踩過的坑

- **2026-08-26｜Lite App PDP DS swap**：Instance 內本地 frame（如 `img`）不能直接結構替換 → 改 **main component** 才會同步。OOS demo 用獨立 Page／instance override（`PDP IMG`＋`Button / Add to cart` 的 `State=OOS`），勿把有貨主元件永久改成 OOS。寫入前先 clone 備份；`search_design_system` 找 Lite App DS 元件。
- **2026-08-12｜Google Maps note**：在 place 詳情頁用 JS／偶發 fill 加 note **常不持久**。穩定做法：開 Saved **list 本體視圖** → 點該列 `Add note` → `browser_fill` → 點下一列 blur 存檔；note 預設 **`地區｜景點名`**。詳見 `google-maps-bookmark` skill。
- **2026-08-23｜Google Maps 批次存**：單一 browser + CDP `saveToList` 最快；subagent 無法共用已 lock tab；Cloud `cursor-ide-browser` 可能 Aborted／需 Local Agent + 已登入 Google。
- **Cloud Agent 瀏覽器 ≠ 本機／手機 Chrome**：在 phone／本機登入 Google／Wanderlog，不代表 VM 已登入。Wanderlog 用 Cloud Agent Secret `WANDERLOG_COOKIE`（或例外時貼 `connect.sid`）繞過瀏覽器登入。已在跑的 Cloud Agent 讀不到新 Secret，須新開。
- **2026-09-15｜Shopline Admin 匯出**：modal 須先選 **`duringDates`** radio，日期欄位才 enable；否則只匯「目前頁面」。Admin（`_shopline_sso_session_id`）與 Shoplytics（`shoplytics-dashboard.sid`）係不同 cookie。Secret 名 **`SHOPLINE_COOKIES`**；新 secret 須新開 agent。
- **2026-08-14｜Wanderlog place search**：河口湖等離 trip center 較遠時加大 `radius`；`place_id` 為 undefined 的 autocomplete 結果要跳過；「已存在」用 note 中文名判斷，勿 fuzzy 英文 match。
- **2026-08-21｜恒生 e-Statement**：信用卡結單 **不會** PDF 附件寄 Gmail（只有提示）。Cursor Browser Tab 下載常落 hidden iframe／blob，CDP 難自動存檔 → `claim-cursor` 以檢查 Expense folder + 引導手動下載為主。Expense 年月資料夾勿用路徑斜線建成 `7/26` 巢狀。
- **2026-08-25｜Google Calendar 全日時差**：`allDay` + `YYYY-MM-DDT00:00:00+08:00` 會被寫成 **前一日**。正確：`startTime`／`endTime` 用 UTC `T00:00:00Z`（結束為翌日），再核對回傳的 `start.date`。
- **2026-09-01｜Cursor 開 PDF**：Cursor IDE **無法預覽 PDF**（Binary file not supported）。參考文件用 `.md`；PDF 用 macOS Preview／Finder 開。Cloud agent 建檔後本機需 `git pull origin main` 先見到。
- **2026-09-14｜Cloud Agent checkout ≠ 本機 folder**：Agents 視窗／Cloud Files「已 checkout」只係 VM。本機 `Melessa AI Agent` 要自己 `git fetch origin <branch>` + `checkout` 先見到新 folder。Cloud **Files** 右鍵無 Open in Browser → **Download**，或本機 `open path/to/file.html`。

## 不應記錄

- password、API key、credential
- 薪酬、身份證、員工／客戶個人資料
- 任何未經 Melessa 確認可長期保存的敏感內容

## 入職日期

2026-07-08