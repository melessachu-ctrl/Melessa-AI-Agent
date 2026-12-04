# Latest State

> 最後更新：2026-12-04

## 最近完成

- **2026-12-04**：重裝 **`test-case-preparation`**（v1.1.0）入 Melessa 真源＋Sasa 路由；symlink／Cloud user store 已接。**不**進 UIUX-Skills manifest。`standardized-technical-prd`／`user-story-journey-mapper` 仍未重裝
- **2026-12-03**：寫 spec／PRD／開 Confluence 用 **`hktvmall-pm-spec`**。當日曾移除 `standardized-technical-prd`、`test-case-preparation`、`user-story-journey-mapper`（QA 自己有測試 skill）。Manifest 改為 19 個 skills，含 `hktvmall-pm-spec`。Plugin 副本同步為 **0.7.15**
- **2026-11-18～19**：Subscription（套票）MMS／CSIS 子 spec 0.2；parent／child 加 TOC。`standardized-technical-prd` **v3.1.0** 每次 publish 必加 Confluence TOC（§3.1）。Plugin **0.7.11**（`4aa5651`）
- **2026-11-17**：**`pm-skills`** 取代 `hktvmall-pm`。真源是 `standardized-technical-prd`、`test-case-preparation`、`user-story-journey-mapper`，並進 UIUX-Skills。Plugin 附同一份。Jira 只在 spec 已齊且對方要求時開
- **2026-11-16**：HKTVmall Figma **元件化決策** — 重覆且 DS 無整塊 component → 本檔 **local component**（組合殼，內嵌 DS Button／Badge 等）；整頁多 state → **整頁 component＋section slot**；不走 DS Write Gate，仍過 Screen Token Bind。真源：`hktvmall-figma-design-system`、`uiux-design-studio`、`apply-design-system`
- **2026-10-27**：**apple-design** 收進真源（上游 `914b6a3`）。App 設計／評審只有 Apple 原生功能才讀；description 已收窄。月更 GHA 每月 1 號 09:15 HKT，與 ui-ux-pro-max 分開。已加入 UIUX-Skills manifest
- **2026-10-23**：本機拉入 **`uiux-design-studio` HKTVmall Screen Token Bind Gate**（`acfc7cb`）；UIUX-Skills 已 sync；月更 Cursor Automation 草稿通知改 **`#melessa-cursor`**
- **2026-10-22**：**Receipt Buddy** 訪客示範模式 — `/demo` 即棄 household、OCR 上限 3、分享／成員 disabled＋hints；login／signup「以訪客身份試用」在 glass-card 外；Portfolio 深連結 `https://receipt-buddy.lovable.app/demo`；`project_id` `65e78316-0f7d-4004-b3e6-28d9aeac9fa5`
- **2026-10-05**：**Search Result category tree** — 護膚化妝 18 卡改 SubCate Card＋美妝 Brand Logo Section；圖上字下（1）把超級市場品牌列／divider 移入「全部零食甜品」下，並換成零食甜品熱門品牌；fileKey `SPD3XrBhgiW57uBo28UxjZ`
- **2026-09-11**：Google Calendar 全日 🩸（今日）；建立 **`period-calendar`** skill（黎 m 即記／問幾時即查日曆）；symlink + Sasa 路由；**不**進 UIUX-Skills
- **2026-09-10**：Wanderlog「**東京 Food**」加 **燗アガリ**（17 places）；Cloud Agent Secret **`WANDERLOG_COOKIE`**（Runtime Secret）已驗證；`update-wanderlog` 先讀 env
- **2026-09-08**：**MABS Ad Platform V2** — search result 瀑布流 Ad 模組等比縮至欄寬 124.95；2×2 SKU 圖／價／Saved 對齊橫向模組 A；fileKey `gvyP4YrHEXraz9b3071uLY`
- **2026-09-07**：`uiux-design-studio` 跨專案規則改為優先讀 `rules/*.md`（非 Cursor／Spaces）；專案特例加 `AGENTS.md`
- **2026-09-07**：UIUX-Skills **rules 雙軌** — Melessa sync 複製 `.mdc` 時一併寫出 portable `.md`（`sync/sync-uiux-skills.sh`）
- **2026-09-04**：**KA Price**＋**Search Result 3-4 Columns** Figma — 真實 SKU（出前一丁／美素佳兒）、價格一位小數、Show KA Off＋Cart；fileKeys `sVR8HBaQAfiJp5SqPfA1lo`／`SPD3XrBhgiW57uBo28UxjZ`
- **2026-09-03**：**3rd Party Login** Permissions List → 7 項獨立權限（Consent ZH 主元件＋`3911:222`「您已授權」）；fileKey `3gnFYaXhhARa39OqRf0MdX`
- **2026-09-01**：**UIUX Design Agent** 規劃 — 8 步實施手冊 `01_Action_Center/outputs/docs/UIUX_Design_Agent_Implementation_8_Steps.md`；Hermes 同級 read-only lookup agent 架構；Slack `#agent-uiux-design`／`@uiux-design-agent`；刪 `.tmp-pdp-assets`
- **2026-08-28**：Sasa 長期記憶 — **現居**香港仔中心港富閣、**前址**炮台山 Le Sommet 豪廷峯（`MEMORY.md`「個人／居住」）
- **2026-08-27**：Cursor 接入 **Lovable MCP**（`mcp.lovable.dev`）＋ Lovable plugin；skill **`lovable-mcp-server-guide`**
- **2026-08-27**：Cursor 接入 **Base44 MCP**；skill **`base44-mcp-server-guide`**
- **2026-08-26**：Google Maps「**東京美食**」— Trip.com **12/13** 已存＋`地區｜景點名` note（list **15** places；鮪魚一代閉店略過）
- **2026-08-26**：Lite App Figma — 主元件 `PDP - 黑價＝SP` 的 `img` → DS **`PDP IMG`**；新建頁 **`PDP v3.0 (OOS)`**（IMG＋Add to cart 皆 OOS）
- **2026-08-25**：本機 Portfolio Designer → Melessa skill **`portfolio-designer`**（文案＋mockup；symlink + Sasa 路由）
- **2026-08-25**：Google Calendar — **UO854**／**UO871**（HKG↔NRT）＋全日 **✈️東京旅行**（16–22 Sep 2026）；**預設關提醒**寫入 `MEMORY` + `~/.cursor/rules/google-calendar-no-reminders.mdc`
- **2026-08-24**：Finish session 自動寫 observation log（含 Skills 欄）
- **2026-08-23**：Trip.com 東京美食 **13 間** → Wanderlog「**東京 Food**」；「**東京景点**」note 補齊；skill 統一 `地區｜景點名`
- **2026-08-21**：建立 `claim-cursor` skill；July Cursor receipt → Expense `7:26`
- **2026-08-14**：Wanderlog「富士山河口湖景點」10 景點；`update-wanderlog` skill merge `main`

## MCP（Cursor，2026-08-27）

| Server | 狀態 | Guide skill |
| --- | --- | --- |
| Figma / Slack / Google Workspace | 已連 | （既有） |
| Base44 `user-base44` | 已連 | `base44-mcp-server-guide` |
| Lovable `user-lovable`＋plugin | 已連 | `lovable-mcp-server-guide` |

## Lite App Figma（2026-08-26）

| 項目 | 狀態 |
| --- | --- |
| 檔案 | [HKTVmall — Lite App](https://www.figma.com/design/rCF6Dj4hH8rb2lPd85i3C3/HKTVmall---Lite-App)（`rCF6Dj4hH8rb2lPd85i3C3`） |
| PDP IMG | 主元件已換 DS `PDP IMG`（Default）；[範例 instance](https://www.figma.com/design/rCF6Dj4hH8rb2lPd85i3C3/HKTVmall---Lite-App?node-id=17081-17574) |
| OOS Demo | 頁 `PDP v3.0 (OOS)` · frame `PDP - OOS` · [開啟](https://www.figma.com/design/rCF6Dj4hH8rb2lPd85i3C3/HKTVmall---Lite-App?node-id=19013-3220) |
| 備份 | `Backup - img (pre PDP IMG)`（`19012:3242`）— 確認後可刪 |

DS 元件：`PDP IMG`（Default｜OOS）；`Button / Add to cart`（`Page=PDP, State=OOS`）

## MABS Ad Preview Figma（2026-09-08）

| 項目 | 狀態 |
| --- | --- |
| 檔案 | [MABS — Ad Platform — V2](https://www.figma.com/design/gvyP4YrHEXraz9b3071uLY/MABS---Ad-Platform---V2)（`gvyP4YrHEXraz9b3071uLY`） |
| 瀑布流 Ad | [30295:5246](https://www.figma.com/design/gvyP4YrHEXraz9b3071uLY/MABS---Ad-Platform---V2?node-id=30295-5246) — 已 `rescale` 至欄寬 **124.95**（約 0.70×）；1x 原稿 `30295:4961` 仍 178×292 |
| SKU 內容 | 對齊橫向模組 [A 26989:9768](https://www.figma.com/design/gvyP4YrHEXraz9b3071uLY/MABS---Ad-Platform---V2?node-id=26989-9768) 前四格：$174.00/-26%、$74.90/-15%、$199.00/-46%、$41.00/-12% |
| 踩坑 | 此 preview 是縮尺 2-col，勿把 1x 178 模組直接丟進欄；`rescale` 才會連字級；Redbox SKU 與 For You Search 元件不同（圖 hash + Price prop + 父層 Saved overlay） |

## Search Result／KA Price Figma（2026-09-04；category tree 2026-10-05）

| 項目 | 狀態 |
| --- | --- |
| KA Price | [HKTVmall — KA Price](https://www.figma.com/design/sVR8HBaQAfiJp5SqPfA1lo/HKTVmall---KA-Price)（`sVR8HBaQAfiJp5SqPfA1lo`）— Typography Regular；真實 SKU sections |
| Search Result | [Search Result — 3-4 Columns](https://www.figma.com/design/SPD3XrBhgiW57uBo28UxjZ/Search-Result---3-4-Columns)（`SPD3XrBhgiW57uBo28UxjZ`）— 多 section 一位小數；`21354:131898` Show KA Off＋Cart |
| 護膚化妝 | [PC - Subcate](https://www.figma.com/design/SPD3XrBhgiW57uBo28UxjZ/Search-Result---3-4-Columns?node-id=24219-52223) — 18 卡為 SubCate Card `Layout=Default, Selected=Off`；標題下有美妝 Brand Logo Section |
| 零食甜品品牌列 | [圖上字下（1）](https://www.figma.com/design/SPD3XrBhgiW57uBo28UxjZ/Search-Result---3-4-Columns?node-id=23987-694) — 品牌列在「全部零食甜品 >」下；熱門品牌來自分類 `AA11150000000`。Phone 已 detach（`24239:749`），勿再改主元件 `with Brand` `9227:25187` |
| 踩坑 | VIP／專屬價折扣價在 Price card **子樹**內層 frame；Unit Price 可能多 instance；`Show KA 1` 在 RP、`Show KA` 在 Price card。Instance 內 auto-layout 子層設 `visible=false` 會刪掉圖層；要從單一 demo 移除先 detach。分類熱門品牌以 submenu 的 `data-maincat` 為準，alt 可與圖片不一致 |

## 3rd Party Login Figma（2026-09-03）

| 項目 | 狀態 |
| --- | --- |
| 檔案 | [HKTVmall — 3rd Party Login](https://www.figma.com/design/3gnFYaXhhARa39OqRf0MdX/HKTVmall---3rd-Party-Login)（`3gnFYaXhhARa39OqRf0MdX`） |
| Permissions List | 7 項獨立權限（帳戶資料＋編號／電郵／會員級別／手機／送貨地址／付款資料） |
| Consent ZH | [3rd Party Consent](https://www.figma.com/design/3gnFYaXhhARa39OqRf0MdX/HKTVmall---3rd-Party-Login?node-id=3907-1420) |
| 已授權列表 | [PermissionsList](https://www.figma.com/design/3gnFYaXhhARa39OqRf0MdX/HKTVmall---3rd-Party-Login?node-id=3911-222) |

## 旅行規劃

### Google Calendar（2026-09）

| 項目 | 日期／時間 | 提醒 |
| --- | --- | --- |
| UO854 HKG→NRT | 16 Sep 01:15→06:45 | 關 |
| ✈️東京旅行（全日） | 16–22 Sep | 關 |
| UO871 NRT→HKG | 22 Sep 17:05→21:00 | 關 |

### Wanderlog（行程：`afnmohflkhpeqqpp`｜前往Tokyo的旅行）

| Section | 狀態 | Note 格式 |
| --- | --- | --- |
| 東京景点 | 16 景點，交通+特色已補 | 粗體 `地區｜景點名`（部分仍為舊標題，可再統一） |
| 東京 Food | **17** places（含 2026-09-10 新宿｜燗アガリ） | 粗體 `地區｜景點名` + 交通 + • 特色 |
| 富士山河口湖景點 | 10 景點 | 舊版粗體中文名 + 交通（尚未加 `地區｜`／特色 bullet） |

更新方式：Cloud Agent Secret **`WANDERLOG_COOKIE`**（Runtime Secret）→ 開**新的** Cloud Agent，依 **`update-wanderlog`** skill（不必每次貼 cookie）

### Google Maps

| List | 狀態 |
| --- | --- |
| 東京美食 | **完成** — Trip.com **12/13**（一代閉店略過）；list **15** places；note 皆 `地區｜景點名`（2026-08-26） |
| 東京 | 13 景點 + 繁中 note（2026-08-12；可升級為 `地區｜` 格式） |

Maps 更新：**Local Agent** + `google-maps-bookmark` skill（Cloud browser 常無法登入 Google）

## Skills（note 格式，2026-08-23）

| Skill | Maps / Wanderlog 標題 |
| --- | --- |
| `update-wanderlog` | 粗體 **`地區｜景點名`** + 交通 + • 特色 |
| `google-maps-bookmark` | 純文字 **`地區｜景點名`**（交通／特色放 Wanderlog） |

**Portfolio（2026-08-25）**：`portfolio-designer` — Lovable project details 中英對照文案 + device mockup；觸發詞見 skill。

**Lovable MCP（2026-08-27）**：`lovable-mcp-server-guide` — 建／改／部署 Lovable 專案；與 `portfolio-designer` 分工見 skill。

Symlink：`~/.cursor/skills/` → `02_Knowledge_Base/skills/`

## UIUX Design Agent（2026-09-01）

| 項目 | 狀態 |
| --- | --- |
| 實施手冊 | ✅ `01_Action_Center/outputs/docs/UIUX_Design_Agent_Implementation_8_Steps.md` |
| Agent 命名 | UIUX Design Agent（Slack `@uiux-design-agent`） |
| PoC repo 路線 | Phase 1 Melessa → Phase 2 `HKTV-UIUX-Design-Agent` |
| 8 件套 / design-index | ⏳ 未建 |
| Hermes 接 Slack | ⏳ 待 PM team 對齊 Step 0 |

## 下一步

- [ ] UIUX Design Agent PoC：`design-index/` 首個 YAML + Cursor Figma MCP 試跑（Step 2–3）
- [ ] 同 Hermes PM team 對齊 inter-agent Slack schema（Step 0）
- [ ] （可選）用 Lovable MCP 實際改 `melessa-chu-design` 或建新專案做煙測
- [ ] （可選）刪 Lite App 畫布備份 `Backup - img (pre PDP IMG)`
- [ ] （可選）用 `portfolio-designer` 寫一則新專案文案做端到端驗證
- [ ] （可選）河口湖 10 景點 note 升級為 `地區｜` + 特色 bullet
- [ ] （可選）Maps「東京」list note 升級為 `地區｜景點名`

## 結構速覽

```
Melessa AI Agent/
├── 02_Knowledge_Base/skills/{lovable-mcp-server-guide,base44-mcp-server-guide,portfolio-designer,...}/
├── 03_Agents/Personal_AI_Assistant/sessions/2026-10-05_search-result-cate-brand.md
└── 04_Memory_Logs/                      ← 本檔案
```
