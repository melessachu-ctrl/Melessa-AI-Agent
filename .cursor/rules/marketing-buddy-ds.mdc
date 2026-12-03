---
description: "Marketing Buddy / MKGB Figma 設計必須用 Marketing Buddy DS（text／color tokens；icon 來源規範）。跨專案規則。"
alwaysApply: true
---

# Marketing Buddy / MKGB — Design System

## 觸發條件

下列**任一**成立時，視為 Marketing Buddy／MKGB 設計任務，**必須**套用本規則：

- 使用者提及：**Marketing Buddy**、**MKGB**、**Marketing Buddy DS**、**MB DS**
- 任務目標為 Marketing Buddy Design System Figma 檔（`fileKey`：`dR3ATshJMDaGHOG0Y3R6Ew`，或檔名含上述關鍵詞）
- 呼叫 **`uiux-design-studio`** 且任務屬 Marketing Buddy／MKGB UI/UX（admin、form、settings、Prototype、DS 補洞）

## 預設 Design System

| 欄位 | 值 |
| --- | --- |
| 名稱 | Marketing Buddy - Design System |
| Figma URL | https://www.figma.com/design/dR3ATshJMDaGHOG0Y3R6Ew/Marketing-Buddy---Design-System |
| `fileKey` | `dR3ATshJMDaGHOG0Y3R6Ew` |

使用者若明確指定其他 DS，以使用者指定為準。

## Text & Color（必做）

- **Text**：一律套用 DS 的 **text styles**（例如 H1–H6、Body、Subtitle、Button 等）；禁止裸 `fontSize`／系統字頂替
- **Color**：一律套用 DS 的 **color styles／tokens**（fills、strokes、文字色、icon 色）；禁止未對應 token 的手填 hex
- 缺口列「待新增／待盤點」，不得默默自創替代樣式（除非使用者當次明確指定例外）

## Icons

1. **優先**用 Marketing Buddy DS 內已有 icon
2. 若 DS **找不到**對應 icon → 到 [iconify - Material Symbols](https://icon-sets.iconify.design/material-symbols/) 選合適 icon
3. Material Symbols 優先選 **Rounded** 與 **Outline** style
4. Icon **顏色必須**用返 DS 的 color tokens（唔好用 Iconify 預設色或隨意 hex）

## Form 元件命名（AI／Assets 搜尋）

Form Settings 頁用 `Form/…` 前綴。易混淆者：

| 名稱 | 用途 |
| --- | --- |
| `Form/Select field` | 表單列內的下拉／選取欄（觸發器＋欄位殼） |
| `Form/Dropdown menu` | 浮層選單：`With Checkbox=Off` 文字 option；`With Checkbox=On` multi-select checkbox 清單 |
| `Form/Dropdown option` | Dropdown menu 文字列（Selected On／Off） |
| `Form/Edit Popover` | 列操作選單（Edit／Preview／…／Delete） |
| `Form/Platform` | Platform Section（All／Web／App） |
| `Form/Multiple Input` | 可增刪設定列區塊（內可掛 Dropdown menu） |

勿再建獨立「Settings section/Options」——checkbox 浮層一律用 `Form/Dropdown menu`（`With Checkbox=On`）。

## 必做流程（Figma）

1. **先搜尋、再新建**：`search_design_system`／於 DS 檔盤點既有 token／元件；禁止未查庫前從零畫基礎輸入、按鈕、表單列
2. **library-first**：以 DS 元件組合為主；缺口才提案新增並標註為 DS 變更
3. 寫入前讀 `figma-use`；多區塊對齊讀 `apply-design-system`；建／改 DS 元件另過 `uiux-design-studio`「DS Component Write Gate」
4. Final Pack／交付須列出採用的 DS 名稱、`fileKey`、主要 text style／color token（未知則標待盤點）
