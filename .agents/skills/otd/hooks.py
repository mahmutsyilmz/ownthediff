"""Read-only coaching reminders. Never persist a prompt, patch or tool result."""

import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # Python -I omits this directory.
from ticket import ROOT, last_ticket, reminder, selected_project

# Phrases are matched on the casefolded prompt. Add a language by extending each group.
WRAP_UP = re.compile(
    r"\b(wrap up|end (the )?session|call it a day|done for today|stop here|"
    r"continue tomorrow|bugünlük|yarın devam|burada bırakalım|paydos)\b"
)
REVIEW = re.compile(
    r"\b(demo|review|open a pr|merge|close (the |this )?ticket|it'?s done|i'?m done|"
    r"teslim|incele|pr aç|bitti|kapatal[ıi]m)\b"
)
STAND_UP = re.compile(r"\b(stand[ -]?up|daily|günlük toplantı)\b")


def product_edit(event, home):
    args = event.get("tool_input", {})
    if isinstance(args, str):
        args = {"patch": args}
    if not isinstance(args, dict):
        return False
    path = args.get("file_path") or args.get("filePath") or args.get("path")
    patch = args.get("patch") or args.get("patchText") or args.get("input") or ""
    paths = [path] if path else re.findall(
        r"^\*\*\* (?:Update File|Add File|Delete File|Move to): (.+)$", patch, re.M
    )
    if not paths:
        return False
    lines = (home / "project.md").read_text(encoding="utf-8-sig").splitlines()
    folder = next((line[8:] for line in lines if line.startswith("Folder: ")), "")
    if not os.path.isabs(folder):
        return False
    # Compare names only. Never open a path supplied by a tool or project note.
    for name in paths:
        target = Path(os.path.abspath(Path(event.get("cwd") or ROOT) / name.strip()))
        if Path(folder) not in target.parents:
            continue
        relative = target.relative_to(folder)
        if relative.parts[0].lower() in {".otd", ".git", ".agents", ".claude", ".codex", ".opencode"}:
            continue
        return True
    return False


def context(event):
    home = selected_project()
    if not home:
        return
    last = last_ticket(home)
    kind = event.get("hook_event_name")
    if kind == "SessionStart":
        return reminder(home, last)
    if not last:
        return
    lines = last.read_text(encoding="utf-8-sig").splitlines()
    if len(lines) < 2 or lines[1].strip() != "Status: Active":
        return
    if kind == "PostToolUse" and product_edit(event, home):
        return ("In OTD, a project file changed. Check the diff before relying on old tests "
                "or review, record it under the ticket's Diff and recheck only affected evidence. "
                "An edit is not a test result, and the junior walks through it before acceptance.")
    if kind != "UserPromptSubmit":
        return
    prompt = event.get("prompt", "").casefold().replace("i̇", "i")
    if WRAP_UP.search(prompt):
        return ("In OTD, finish the handoff now. Update Next: with one concrete action, "
                "unresolved blockers and help used. Do not close the ticket for a pause.")
    if REVIEW.search(prompt):
        hint = ("For OTD review use otd-review. Verify current evidence and the junior's "
                "own walk-through of the diff.")
        if any("not run" in line.casefold() for line in lines if line.startswith("|")):
            hint += " The ticket still lists an unrun case. Check it before acceptance."
        return hint
    if STAND_UP.search(prompt):
        return "In OTD, use otd-pm for a short stand-up based on the last observation and blocker."


if __name__ == "__main__":
    try:
        event = json.load(sys.stdin.buffer)
        hint = context(event)
        if hint:
            print(json.dumps({"hookSpecificOutput": {
                "hookEventName": event["hook_event_name"], "additionalContext": hint
            }}))
    except (OSError, ValueError, TypeError, AttributeError, SystemExit):
        # A bad note or unsupported event must never interrupt the learner.
        pass
