---
name: requirement-sign-off
description: "Draft an unsent Requirement Sign-off email in Cecilia Cheung's Cashback format: spec link, timesheet label, phase scope, target build date, and a manday table. Triggers: requirement sign-off, sign off email, Requirement Sign-off, 需求簽核, 簽核電郵."
---

# Requirement Sign-off 電郵

每次請求只交一封**未寄出**的英文簽核電郵。跟 Cecilia Cheung 2026-08-28 那封 Cashback sign-off 的結構，不要跟 Project Label 審批信。

她沒有明確說寄出或 send，就不要寄、不要建會送出的草稿。不要簽成 Cecilia。

## 缺了就先問

以下缺一就先問，不要猜、不要從上一個 project 補：

1. **To**（電郵）同 **Business Owner** 的名字（放在 `Dear` 後面）。Cc 她沒給就不要加。
2. **Timesheet label**（她給的原文字串，例如 `PM_Subscription (Unbudget)`）。
3. **Target build date**。
4. **各 team 的 manday**。她講 unknown 的 team 留 `Unknown`，不要估。
5. **Requirement spec 連結**。對話裡已有該 project 的 spec 就用那條，不要再問。

同一輪她已經給齊，就直接寫，不要再問一次。

稱呼固定寫 `Dear {Business Owner},`。她沒給 Business Owner 的名字就先問，不要從電郵猜，也不要用 `Hi,`。

## 範圍

範圍只寫她指定的 phase。她沒指定就寫 spec 的 Phase 1，並在回覆講明。

先讀該版 spec，再寫成幾條短項，每條一行，像 Cashback 那封。不要貼 spec 全文，不要把 TBC 寫成已定範圍。不要抄另一個 project 的範圍、收件人或人日。

## 日期同人日

Target build date 寫成 `{Mon} {D}, {YYYY}`（例 `Jan 31, 2027`）。她用 D/M/YYYY 時，月份在前的數字日期當 D/M/YYYY。

總人日只加已給數字的 team。有 Unknown 就寫 `{n} mandays confirmed. {teams} are still unknown.` 不要把 Unknown 當 0 加進總數。

Team 列用她這次給的隊伍名稱。不要預設永遠是 Frontend、Product Service、MMS、HSS、QA。

## 電郵正文

```
Subject: [Requirement Sign-off] {Project} - {short title}

Dear {Business Owner},

Please review and sign off on the requirement below. Details are as follows:

1. Requirement Spec:
{spec url}

Timesheet Label: {label}

Scope (Phase {n}):
1. {one line}
2. {one line}

Target Build Date: {Mon D, YYYY}

Total estimated development time: {sentence}

- Breakdown:

Best Regards,
Melessa Chu
Product Management
Hong Kong Technology Venture Company Limited
```

Details 欄每隊一句，對應該隊在這次範圍裡做的事。不要發明 Melessa 的電郵、電話或其他人的地址。

## 人日表（給她複製進 Apple Mail）

正文裡的 Breakdown 不要用直排文字，也不要用 markdown pipe。Apple Mail 沒有插入表格，貼純文字不會變成表。

在回覆裡、電郵正文之外，另出一張 HTML table，直接寫在訊息裡，不要包 code block。她選中這張表複製，再貼進電郵，就會是表格。

欄位固定：Team、Details、Estimated Mandays。列用她這次給的隊伍。數字用她給的；Unknown 就寫 Unknown。

```html
<table border="1" cellpadding="6" cellspacing="0">
  <tr><th>Team</th><th>Details</th><th>Estimated Mandays</th></tr>
  <tr><td>{Team}</td><td>{one line}</td><td>{number or Unknown}</td></tr>
</table>
```

## 回覆她

用繁體中文包住英文電郵，列出 Subject、To、Cc（沒有就寫沒有）、Body。人日表用上面的 HTML table 另放一段，方便她複製。說明電郵尚未寄出。仍缺的必填項分開標出。
