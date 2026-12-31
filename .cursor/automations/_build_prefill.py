import json
from pathlib import Path

root = Path(__file__).resolve().parents[2]
here = Path(__file__).resolve().parent


def extract_prompt(md_path: Path) -> str:
    lines = md_path.read_text().splitlines()
    # Prompt lives in the ```text ... ``` block that ends just before "## 建立步驟".
    heading_idx = next(i for i, line in enumerate(lines) if line.startswith("## 建立步驟"))
    start = next(i for i, line in enumerate(lines) if line.strip() == "```text") + 1
    end = None
    for i in range(heading_idx - 1, start - 1, -1):
        if lines[i].strip() == "```":
            end = i
            break
    if end is None:
        raise SystemExit(f"prompt block not found: {md_path} start={start} heading={heading_idx}")
    return "\n".join(lines[start:end])


def prefill(name: str, description: str, cron: str, prompt: str) -> dict:
    return {
        "name": name,
        "description": description,
        "workflow": {
            "triggers": [{"cron": {"cron": cron}}],
            "actions": [{"slack": {}}],
            "prompts": [{"prompt": prompt}],
            "gitConfig": {
                "repo": "melessachu-ctrl/Melessa-AI-Agent",
                "branch": "main",
            },
            "model": "",
            "agentOptions": {"skipInstall": False},
            "memoryEnabled": True,
        },
    }


def write_json(path: Path, data: dict, pretty: bool) -> None:
    if pretty:
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    else:
        path.write_text(json.dumps(data, ensure_ascii=False))
    print(f"wrote {path} size={path.stat().st_size}")


specs = [
    {
        "md": root / "sync/cursor-automation-ui-ux-pro-max-monthly.md",
        "stem": "monthly-ui-ux-pro-max-dependency-audit",
        "name": "Monthly ui-ux-pro-max dependency audit",
        "description": "每月確保三條 upstream sync 有結果，等下游完成後審計 ui-ux-pro-max 依賴；Slack 在結果確定後通知；有改動則開 PR 等確認",
        "cron": "0 10 1 * *",
        "asserts": ["完成準則", "有依賴改動 ⇒ 有 PR", "只由本條觸發", "Sync UIUX-Skills"],
        "audit_json": True,
    },
    {
        "md": root / "sync/cursor-automation-apple-design-monthly.md",
        "stem": "monthly-apple-design-sync",
        "name": "Monthly apple-design sync check",
        "description": "每月等 apple-design 上游同下游結果確定後 Slack `#melessa-cursor`；下游成功且有更新才另發 `#uiux-designer`",
        "cron": "30 10 1 * *",
        "asserts": ["完成準則", "唔好自己觸發", "Sync UIUX-Skills", "60 分鐘"],
        "audit_json": False,
    },
    {
        "md": root / "sync/cursor-automation-marketingskills-monthly.md",
        "stem": "monthly-marketingskills-sync",
        "name": "Monthly marketingskills sync check",
        "description": "每月等 12 個 marketing skills 的上游同下游結果；對一下 studio／review；Slack 在結果確定後通知；4 個設計師 skill 正文有變且下游成功才另發 `#uiux-designer`",
        "cron": "45 10 1 * *",
        "asserts": ["完成準則", "唔好自己觸發", "Sync UIUX-Skills", "有依賴改動 ⇒ 有 draft PR"],
        "audit_json": False,
    },
]

for spec in specs:
    prompt = extract_prompt(spec["md"])
    for needle in spec["asserts"]:
        if needle not in prompt:
            raise SystemExit(f"{spec['md'].name} missing {needle!r}")
    data = prefill(spec["name"], spec["description"], spec["cron"], prompt)
    write_json(here / f"{spec['stem']}.prefill.json", data, pretty=False)
    write_json(here / f"{spec['stem']}.prefill.pretty.json", data, pretty=True)
    if spec["audit_json"]:
        audit_path = here / "monthly-ui-ux-pro-max-dependency-audit.json"
        audit = json.loads(audit_path.read_text())
        audit["description"] = spec["description"]
        audit["prompt"] = prompt
        audit["trigger"]["timezone_note"] = (
            "每月 1 號 10:00；若編輯器以 UTC 顯示請改為 0 2 1 * *（= 10:00 HKT）。"
            "Schedule 唔保證 GitHub sync 已跑完；本條要等結果確定先通知"
        )
        audit_path.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n")
        print(f"wrote {audit_path} prompt_len={len(prompt)}")
