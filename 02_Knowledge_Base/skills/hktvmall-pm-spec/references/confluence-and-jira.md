# Confluence publishing and Jira gate

Tool names differ by runtime. Discover the tool list before calling. Never invent a tool name.

| Capability | Cursor / Claude (Atlassian MCP) | If the tool is missing |
|---|---|---|
| Site | `cloudId` `hongkongtv.atlassian.net` | `getAccessibleAtlassianResources` once, then reuse `cloudId` |
| Read a page | `getConfluenceContent` (`content_format: html`, `detail: full`) | REST `GET /wiki/api/v2/pages/{id}?body-format=storage` |
| Create | `createConfluenceContent` | `POST /wiki/api/v2/pages` |
| Edit | `updateConfluenceContent` with `edits` by `data-local-id` and the latest `snapshotToken` | Full-body write only after a fresh read |
| Upload | `discover` → `executeWrite` name `createConfluenceAttachment` (`contentId`, `localFilePath`, `fileSize`) → run `uploadCommand` → read the media id | Placeholder, then the user attaches |
| Jira read / create | `getJiraIssue`, `createJiraIssue`, `editJiraIssue`, `searchJiraIssuesUsingJql` | REST `/rest/api/3` |
| Account id | `discover` → lookup Jira account id → `executeRead` | Ask the user |
| fixVersion | `discover` → get Jira project versions → `executeRead` | Ask the user |

`cloudId` is a top-level argument on `executeRead` / `executeWrite`, not a field inside `inputs`.

## Draft first

Create or edit a page only after the user says to publish, or the request already names the page and says to write it. "Revise" means edit that page in place.

Re-read the page immediately before every write. If the version moved or the page has edits you did not write, keep those edits and apply only your delta. If they conflict, stop and ask.

## Page location

- Space SPEC Documents, key `SPECDOCS`, spaceId `19202049`.
- Keep the Markdown source in `<feature>/`.

## Create and edit

- Build storage HTML in code from structured data. Pass it as a JSON string. Do not convert Markdown to HTML (nested tables and images are lost).
- No `<html>`, `<head>`, or `<body>`. Escape `&`, `<`, `>`. Use `<code>` for field names, SKU codes, and config keys.
- `<table>`, `<ol>`, and `<ul>` sit directly inside `<td>`, never inside `<p>`.
- Edits: `replaceNode`, `insertNodeAfter`, `insertNodeBefore`, `deleteNode`, using the full UUID in `data-local-id`. Run `insertNodeAfter` on a node before `replaceNode` on that same node.
- On `snapshot_stale`, re-fetch and reapply.
- Edit the published page, not a draft that is behind it.
- After writing, re-fetch. Confirm the version moved, the Index macro is there, the last section is there, and images render. A timed-out write may have landed; re-fetch before calling it a failure.
- Version message: one line naming what changed.

## Index macro

Place this under the Index `h2` and before Background. Headings the reader jumps to must be `h2` or `h3`.

```html
<div data-type="extension" data-extension-key="toc" data-extension-type="com.atlassian.confluence.macro.core" data-parameters='{"macroParams":{"maxLevel":{"value":"3"},"exclude":{"value":"Index"}},"macroMetadata":{"schemaVersion":{"value":"1"},"title":"Table of Contents"}}'></div>
```

Skip inserting a second macro when `data-extension-key="toc"` is already on the page. Update `maxLevel` to 3 if the existing macro stops at 2 and the page has `h3` steps.

## Tables

```html
<table data-layout="center" data-width="760"><tbody>
<tr><th><p>UI</p></th><th><p>Steps</p></th></tr>
<tr><td><p></p></td><td><ol><li><p>A1. Short step.</p></li></ol></td></tr>
</tbody></table>
```

Width stays 760. Do not set `data-layout="full-width"` for a sentence table. A notifications or report table may use up to five columns only when each cell is a few words; if that table still needs horizontal scrolling, split it.

## TBC

Inline, next to the sentence:

```html
<span data-type="status" data-color="red">TBC</span>
```

Yellow (`data-color="yellow"`) when only the design is missing. The closing TBC table is `# | Item | Owner`.

## Images

1. Create the page first. Attachments need the page id.
2. Export frames with Figma `download_assets` (`defaultFormat: png`, `defaultScale: 2`) after `create_session` on that fileKey. Call `whoami` first. View and Collab seats do not export through MCP; ask for PNG files at 2x. Download a temporary URL immediately.
3. Upload each PNG (`createConfluenceAttachment`). Collection is usually `contentId-<page id>`.
4. Embed. Copy `data-id` and `data-collection` from the upload response. Never invent them. Never point `<img>` at a local path.

```html
<figure data-type="media-single" data-layout="center" data-width="60" data-width-type="percentage"><div data-type="media" data-media-type="file" data-id="MEDIA_ID" data-collection="COLLECTION" data-alt="a-pdp.png"></div><figcaption>A. PDP — whitelisted SKU. <a href="FIGMA_FRAME_URL">Figma</a></figcaption></figure>
```

`data-width` 60 for a screen, 80 for a flowchart. Do not set a pixel width in the thousands. A full-page capture does not go on the spec; export the frame for that step.

5. Re-upload the same filename to replace an image.
6. Upload failed (proxy 403 or size): retry once. Then leave `[Image: file.png]` plus the caption, and list filename → section so the user can attach the files.

## Flowchart on the page

Prefer the Mermaid macro when the space renders it and the labels do not overlap. Otherwise render the chart to a PNG (longest edge about 760) and embed at width 80. Keep the Mermaid source in the local Markdown either way.

## Jira gate

Create tickets only when both are true:

1. The published page passes the checklist below.
2. The user asked. If this run just published a complete spec, ask once: "Spec is on Confluence. Create the Jira tickets?" Stop on no or on no answer. If the user already named the page and said to create tickets, do not ask again; still run the checklist.

**Complete** means all of these are true:

- Header has Document owner, Requester, and Systems.
- Background says what the new behaviour replaces.
- Scope has In and Out.
- Each system in the header has a section that says what it must build.
- A design source was used → every changed screen has a screenshot and steps.
- UI copy changes → the copytable link is in the header, ZH is filled in, and new strings have EN and zh_CN.
- App or Web tracking applies → the Kafka sheet exists, or one owned TBC says tracking is out of scope.
- Every TBC has an owner. None of them would change scope, behaviour, or which systems need a ticket.

Designer may stay TBC. The Jira row stays TBC until tickets exist.

If the page is not complete: list the gaps and stop. Do not ask about tickets and do not create any.

### Ticket shape

Ask for build version, dev PIC, and test PIC only after the gate passes, and only if any is missing. Reuse a timesheet label from the Slack thread or an earlier epic when one exists.

**Epic** in `TEAMECOM`: Epic Name; Priority B; Development PIC `customfield_11563`; Testing PIC `customfield_11562`; Build Date `customfield_11200`; Time Sheet Project Label `customfield_11580`. Description: background, spec link, what each system builds, build, open TBC items.

**One child per system**, in that system's project (`HYBRIS`, `EER`, `CSIS`, `HSS`, `HKTVAD`, …) with `parent` = the epic. If the project is not in that list, ask. Never invent a project key.

- Issue type: New Feature or Improvement.
- Summary: `[System] <what it delivers>`.
- Assignee: Document owner, unless the user names someone else. Look up the account id. After create, re-read the ticket; some projects auto-assign.
- fixVersion: `<Project>@YYYY-MM-DD` from that project's versions.
- Description: two lines of background, the link to that system's section, what it must build, the screens for a front-end ticket, and which other ticket owns the other side of an API or event.
- EER also needs System `customfield_10300` and the timesheet label.

After the tickets exist, write the epic key into the header Jira row. Do not set a DRAFT / FINAL / LAUNCHED status; this page does not use that lifecycle.

Slack follow-up only when the user asks for it, and only after tickets exist. Confirm the channel before posting.
