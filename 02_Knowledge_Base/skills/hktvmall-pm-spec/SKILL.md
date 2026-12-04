---
name: hktvmall-pm-spec
description: "Write the HKTV feature spec and PRD on Confluence SPECDOCS. Short and human-readable: point form, narrow tables, a jumpable table of contents, a screenshot beside each UI change, inline TBC tags, and a concise flowchart when the logic branches. Use when the user says 寫 spec, 寫 PRD, 開 Confluence, create a Confluence spec, or asks for a page in the style of Promoter MGM Campaign or HKTVmall App Subscription (定期購套票). This is the spec-writing skill. QA test plans are out of scope."
version: 1.0.0
category: productivity
metadata:
  hermes:
    tags: [spec, prd, confluence, product-management, hktvmall]
---

# HKTVmall PM Spec

The skill for 寫 spec, 寫 PRD, and opening the Confluence feature page. A spec a person can read in one sitting. Quality bar: [HKTVmall App - Subscription](https://hongkongtv.atlassian.net/wiki/x/WIBycwE) (structure) and [Promoter MGM Campaign](https://hongkongtv.atlassian.net/wiki/x/h4ADXwE) (UI | Steps tables, admin field tables). Do not copy the second, older write-up at the bottom of the MGM page.

QA writes its own test plan. This skill does not produce user stories, FR/AC IDs, or a test plan.

## Runtime

Confluence and Jira tool names: `references/confluence-and-jira.md`. Read that file before publishing a page, uploading an image, or creating a ticket.

## House rules

- **Roles.** Confirm **Document owner** (header, default Jira assignee) and **Requester** before writing. Ask once for a missing name.
- **Language.** Chat in the user's language. Write the spec in English. Quote product UI in 「」. Do not invent English or zh_CN for an existing string; mark it Existing and copy it from the product, or leave it out.
- **One fact, once**, next to the screen or field it belongs to. The system section does not repeat the journey.
- **Quote real system facts.** Job names, run times, table and field names, and config keys come from the current spec, runbook, ImpEx, config, or code. Unknown → red `TBC` plus an owner.
- **MMS / MMA statuses** are Scheduled / On-going / Completed / On hold. Do not invent Draft / Ended.
- **No Delete on admin business records.** Use On hold or deactivate.
- **Time rules follow the job that applies them.** Name the job and when it runs, or tag TBC with an owner.
- **Never put a redeemable value** (voucher code, token) on the page.
- **A prototype is not a signed-off product.** Missing empty, error, loading, and old-app states are TBC.
- **Figma vs prototype:** ask which wins before writing the conflicting part as fact.
- **HKTVmall prices** in any UI copy show one decimal even when the amount is a whole number: `$289.0`, `$1,530.0`.
- **Copytable** is a link in the header. Do not paste the sheet into the spec.

## Do not write

User stories, FR / AC / RULE IDs, Simulation Steps, Goals & Metrics, a Test-Readiness Inventory, a 12-field status header, or a second full draft at the bottom of the page.

## Procedure

1. Read the sources the user linked (Confluence html + full, Figma, deck, Slack, Jira). Search for the current spec of the same flow so the page can say what the new behaviour replaces. Do not rebuild from a chat cache.
2. Ask once for Document owner or Requester if either is missing. Ask once where to keep the local Markdown if the user has not said; otherwise use `<feature>/` in the working directory.
3. Draft in chat, section by section when the page is long. Do not create or edit a Confluence page until the user says to publish, or the request already names the page and says to write it there.
4. Publish with `references/confluence-and-jira.md`. Space SPEC Documents (`SPECDOCS`, spaceId `19202049`). Title: `<System> - <Feature>` when one system owns it; the feature name when several do.
5. Tickets only after the gate in that same reference. Incomplete → list the gaps and stop. Do not ask about tickets.

## Page

A narrow header table (two columns, label | value), then the sections below. Skip a section that has nothing to say. Do not leave an empty heading.

| Header row | Value |
|---|---|
| Document owner | name |
| Requester | name |
| Figma | file link, or None |
| Copytable | sheet link, or None |
| Epic | key, or TBC |
| Jira | TBC until tickets exist; then the epic key |
| Systems | every system that must build something |
| Target | date or release, or TBC |

1. **Index** — Confluence table-of-contents macro only. Headings are real `h2` / `h3`, not bold paragraphs. `h2` is a chapter (Background, Scope, the flow, each system group). `h3` is a jump target (journey step A / B / C, or one system). Do not use `h4` for anything a reader should jump to. Macro: `maxLevel` 3, `exclude` `Index`, placed under the Index heading and before Background. See the reference for the HTML.
2. **Background and Objectives** — two or three short paragraphs, then one Now | New table.
3. **Scope** — two columns, In | Out, one line per bullet. A removed feature says it was confirmed removed.
4. **Key Terms** — Term | Meaning | Example, one sentence per cell. Only when a reader could mix the words up.
5. **Flow** — title it Full Customer Journey or End-to-End Flow. Letter the steps A, B, C. Each screen is one table: UI | Steps. Steps are `A1.` short bullets; UI labels in 「」. A non-screen rule is a few bullets or a small comparison table. One worked example is one sentence or a small table (`every 1 month · 6 rounds · qty 1 · 逐期付 → $298.1 today`).
6. **Changes in each system** — only what that system must build. A form is Field | Mandatory | Rule.
7. **Edge cases** — Scenario | Expected result. Only when the cases are not already in the flow.
8. **TBC** — a closing table `# | Item | Owner` listing every inline TBC. Decided items are normal sentences, with no tag.

## Tables and width

Two or three columns. A fourth or fifth column is allowed only when every cell is a few words. Center the table, width 760. Do not build a sentence-filled wide table. Details: `references/confluence-and-jira.md`.

## Screens

Every UI change has a screenshot of that step and the points that matter. Crop to the step. Do not paste a full-page capture.

Export with Figma MCP `download_assets` (PNG, scale 2) for each frame URL. Call `whoami` first (it does not use the read quota):

- **Full or Dev seat**, and that account can open the file: export, download the temporary URL immediately, then upload to the page. Keep the frame link under the image.
- **View or Collab seat** (about 20 reads a month), a permission error, or a rate limit: stop. Ask the user to select the frames and Export PNG at 2x, then drop the files in chat or in `<feature>/`. Upload those files. Do not open Figma in a browser to click Export.

`get_screenshot` is for the agent to look at a frame. It is not the image that goes on the page.

No Figma edit in this skill. Writing to the canvas is a different task.

## Flowchart

Draw one when the project has many cases or branching logic (status, pay mode, out of stock, retry). Put it at the top of the flow section, before the screen tables. A straight sequence gets no chart and no "N/A" heading.

The chart is a map. Detail stays in the tables.

- Vertical, top to bottom. About eight nodes on the happy path.
- Each node: the step letter and a short name, plus at most one short line.
- A decision is a few words, with Yes / No on the arrows.
- Exceptions sit in one side node, one line of cases, not a branch per case.
- Happy path, end state, and exceptions use three different colours.
- A sentence of explanation goes under the chart, not inside a node.
- Node letters match the `h3` steps below.

```mermaid
flowchart TD
  A["A. PDP"] --> B["B. Purchase and pay"]
  B --> C["C. Cart"]
  C --> Q{"More rounds left?"}
  Q -->|Yes| D["D. Next round"]
  D --> C
  Q -->|No| F["F. Plan ends"]
  Q -.-> X["Exceptions: OOS, pay fail, expiry"]
```

Keep the Mermaid source in the local Markdown. On the page, use the space's Mermaid macro when it renders this cleanly; otherwise export a PNG, center it, and embed it at diagram width. Check the render for overlapping labels.

## TBC colour

Red status `TBC` on the sentence it blocks. Yellow status `TBC` when only the design is missing and the behaviour is decided. Every tag has an owner, in the sentence or in the closing table.

## Before publish, check

- Index macro is present and headings are real `h2` / `h3`.
- No table needs horizontal scrolling.
- Each changed screen has a cropped image, a frame link, and short steps.
- A branching flow has one sparse chart; a straight flow has none.
- The same fact is not written twice.
- Prices in UI copy use one decimal.
- The page does not end with a second draft.
