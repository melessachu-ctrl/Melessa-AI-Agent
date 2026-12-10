---
name: create-project-label
description: 產出已填的 GP-PRED-01 Project Label Creation Form，以及一封未寄出的審批電郵。Triggers: create project label, Project Label Creation, GP-PRED-01, 開 project label, 項目標籤.
---

# 開 Project Label（GP-PRED-01）

每次請求跟本程序做完兩件事：填好的表格，以及一封**未寄出**的審批電郵。不要沿用另一個 project 的 label、Project Type 或 goal。

## 檔案

| 角色 | 路徑 |
| --- | --- |
| 結構範本（與此 SKILL.md 同目錄） | `GP-PRED-01 Project Label Creation Form.xlsx` |
| 新表格輸出目錄 | 當前 Project store 的 `docs/` |

範本是 Zoom CS 的結構複本：保留 `Sheet1`、隱藏的 `Dropdown`、下拉、資料驗證與格式。第 4 列仍是 Zoom 例子。**只在輸出複本上清掉這些值再填新列**，不要改範本本身。

禁止覆蓋：

- 上面的 skill 範本
- Project store `uploads/GP-PRED-01 Project Label Creation Form - Zoom CS Enhancement.xlsx`
- Project store `docs/GP-PRED-01 Project Label Creation Form - AI Shopping Assistant.xlsx`
- Project store `docs/` 內任何已存在的 xlsx（先問再覆蓋）

輸出檔名：`GP-PRED-01 Project Label Creation Form - {Project Label}.xlsx`。檔名去掉 `\ / : * ? " < > |`。

## 1. 讀範本，只填 Sheet1 第 4 列

用二進位複製範本到輸出路徑（`shutil.copy2` 或 `cp`）。不要把範本 load 完再存回 skill 目錄或 Zoom 上傳檔。

**不要用 openpyxl、pandas 或其他會在存檔時拿掉 `x14:dataValidations` 的程式整份重寫。** 這些驗證在 `xl/worksheets/sheet1.xml` 的 `extLst`，openpyxl 會警告並刪掉。改輸出複本時只換第 4 列的輸入儲存格，其餘 XML（含 `extLst`）保持原樣。改完把 zip 裡其他項目以原本的 `compress_type` 寫回。

`Sheet1` 第 4 列：

| 欄 | 儲存格 | 內容 | 怎麼填 |
| --- | --- | --- | --- |
| A | A4 | Project Label | 她給的原文字串 |
| B | B4 | Project Type | 只能是下拉四個值之一，見下節。沒有預設 |
| C | C4 | Task | **公式，不要打字蓋過** |
| D | D4 | Project Goal and Description | 她給的這次 goal |
| E | E4 | Launch Date | 預設留空。範本沒有 E4 就不要新增 |
| F | F4 | Estimated Project Start Date | 預設今天 |
| G | G4 | Estimated Project End Date | 預設明年 12 月 31 日 |
| H | H4 | Business Owner | 必須與 `Dropdown!I2:I56` 完全一致 |
| I | I4 | Capitalized (Y/N) | **公式，不要打字蓋過** |
| J | J4 | Venture | 預設 `HKTVmall (online)` |

公式（C4、I4，第 5–100 列同一組公式也不要改）：

- C：`=VLOOKUP(B:B,Dropdown!C:D,2,FALSE)`
- I：`=VLOOKUP(B:B,Dropdown!C:J,8,FALSE)`

Project Type 未填時，這兩格維持 `#N/A`。不要把 Zoom 快取的 task 句子或 `Y` 寫進 C／I。若 XML 裡 C4、I4 有舊的計算結果 `<v>`，可刪 `<v>`，`<f>` 必須留下。

B4 目前是 shared string。改成 inline string，並保留 `s="12"`。A4、D4、F4、G4、H4、J4 同樣用 inline string，保留原本的 `s`。文字做 XML escape（`&` `<` `>`）。F4、G4 的日期是文字 `MM/dd/yyyy`（範例 `12/10/2026`），不要寫成 Excel 序號。

下拉來源（`Dropdown` 是隱藏工作表，不要改、不要取消隱藏）：

- Project Type：`Dropdown!$C$2:$C$5` → `Development`、`Enhancement`、`Support & Maintenance`、`Audit & Compliance`
- Business Owner：`Dropdown!$I$2:$I$56`（例子：`Yolanda Wong AI`）。填之前讀這份清單，不要憑記憶加新名字
- Venture：`Dropdown!$K$2:$K$21`（預設精確字串 `HKTVmall (online)`）

`Development` 經公式得到 Capitalized `Y`，Task 為 `Dropdown!D2` 那句 Development 清單。`Enhancement` 也是 `Y`；`Audit & Compliance` 與 `Support & Maintenance` 是 `N`。不要自己鍵入 Y/N 或 Task 句子。

填完後用 zip 確認 `sheet1.xml` 仍有三條 list 驗證：`B4:B100` → `Dropdown!$C$2:$C$5`，`H4:H100` → `Dropdown!$I$2:$I$56`，`J4:J100` → `Dropdown!$K$2:$K$21`。第 4 列不得再出現 Zoom 的 label、goal 或 `Freddie Qiang CS`，除非她這次的 project 就是該字串。

## 2. 缺了就先問，不要填

以下四項缺一就先問，不要猜、不要從別的 project 補：

1. **Project Label**（原文字串）
2. **Project Goal and Description**
3. **Business Owner**（必須是 Dropdown 清單上的值；`Yolanda Wong AI` 與 `Yolanda Wong KOF` 是兩筆，只說 Yolanda 時要問是哪一筆）
4. **Project Type**：`Development` / `Enhancement` / `Support & Maintenance` / `Audit & Compliance`。沒有預設

同一輪她已經給齊，就直接用，不要再問一次。

## 3. 預設值（她有講就以她的為準）

- Venture = `HKTVmall (online)`
- Launch Date 留空
- Estimated Project Start Date = 今天。用 **Asia/Hong_Kong** 的日期，不要用機器 UTC 日期
- Estimated Project End Date = 明年 12 月 31 日（香港曆的下一個曆年），寫成 `12/31/{年}`

她可能用 **D/M/YYYY**。表格要 **MM/dd/yyyy**。`10/12/2026` 是 2026-12-10，寫入 `12/10/2026`。月份與日期補零。含糊的數字日期一律當 D/M/YYYY，除非她當次講明是另一種格式。

## 4. 不要抄另一個 project

不要抄 Zoom CS、AI Shopping Assistant，或對話裡上一個 project 的 goal、Project Type、label。每一份輸出只代表她這一輪指定的 project。

## 5. 存檔

存到當前 Project store 的 `docs/`，檔名含 Project Label。不要覆蓋第「檔案」節列出的檔。

## 6. 草擬電郵，預設不寄

在回覆裡交出草稿。她沒有明確說寄出或 send，就不要寄、不要呼叫會送出郵件的工具、不要代建會送出的草稿。

- **Subject:** `[Request for Approval] Request For Project Label Creation - {Project Label}`
- **To:** Business Owner 的審批地址，以及 `agent1.pred@hktv.com.hk`
- **Cc:** `bpi.cs@hktv.com.hk`, `PRED_HKTV@hktv.com.hk`, `pm@hktv.com.hk`

不知道該 owner 的審批地址就先問，To 留空並在回覆標成未填。不要發明地址。

已知、且**只**適用於 Business Owner 是 Yolanda Wong（`Yolanda Wong AI` 或 `Yolanda Wong KOF`）的地址：`yolanda_approval@offbeattech.com`。這是用過一次的地址，不是每個 owner 的地址。其他 owner 一律另問。她若給了另一個地址，用她給的。

`Dear` 的名字用 Business Owner 顯示名的 first name（`Yolanda Wong AI` → `Yolanda`）。清單值不是人名（例如 `AIDL`、`PRKOC`、`ECMKG`、`Non Chargeable`）時，先問稱呼。

正文用英文，句子不要改：

```
Dear {first name},

We would like to seek your approval for the creation of below project label.

Project Label: {Project Label}

Please review the attached request form and reply "Approved" or "Rejected" to proceed. Thank you.

Best Regards,
Melessa Chu
Product Management
Hong Kong Technology Venture Company Limited
```

不要發明 Melessa 的電郵，簽名不要加電話或其他人的地址。不要簽成 Cecilia Cheung。

她明確要求寄出時才寄。寄的時候用上面的 To／Cc／主旨／正文，附上剛存的 xlsx。仍不知道審批地址，或寄件身分不是她的信箱，就停下來問，不要捏造 From。

## 7. 回覆她

用繁體中文包住英文電郵，列出：

- Subject
- To
- Cc
- Body（英文模板）
- 表格的絕對路徑
- 仍空白的必填項（含未知的審批地址、未填的 Project Type／Label／Goal／Business Owner）

說明電郵尚未寄出。
