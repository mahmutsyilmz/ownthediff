"""Local project briefs and numbered tickets for the three coding assistants."""

import hashlib
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NOTES = ROOT / ".otd"
SELECTED = NOTES / "selected"
BRIEF = """# {name}
Folder: {path}
Started as: {mode}

## Product Manager
User and problem:
Success signal:
First release:
Deferred:

## Business Analyst
Confirmed rules and counterexamples:
Assumptions to check:

## Product Owner
Next work in priority order:

## Senior Developer
Code path and tests:
Decisions that still apply:
Next independent exercise:
"""

TEMPLATE = """# {number} · {title}
Status: Active

## Ticket
User outcome:
Acceptance examples:
Out of scope:
Learning goal:

## Decisions
Junior's choice and reason:
Alternative and trade-off:

## Diff
Files the Coding assistant changed:
Choices it made on its own:
Junior's walk-through (own words):

## Evidence
Code and criteria checked:
| Case | Input | Junior's prediction | Result | Source |
| --- | --- | --- | --- | --- |
| Normal | | | Not run | |
| Boundary | | | Not run | |

## Review
Senior Developer:
Product Owner:

## Handoff
Help understanding (explained or hinted by the team):
Independent attempt (after delivery, new condition, no hints):
Blocker:
Next:
Later:
"""


def local(path):
    if path.resolve() != path:
        raise SystemExit("Use regular files inside .otd, not links.")
    return path


def start(mode, folder):
    target = Path(folder).expanduser().resolve()
    if not target.is_dir():
        raise SystemExit("Choose an existing project directory.")
    # The same folder keeps its notes when a new project gains real code.
    key = hashlib.sha256(os.fsencode(os.path.normcase(target))).hexdigest()[:16]
    home = local(NOTES / key)
    home.mkdir(parents=True, exist_ok=True)
    brief = local(home / "project.md")
    if not brief.exists():
        with brief.open("x", encoding="utf-8") as out:
            out.write(BRIEF.format(name=target.name, path=target, mode=mode))
    local(SELECTED).write_text(key, encoding="ascii")


def selected_project():
    if not local(SELECTED).exists():
        return None
    key = SELECTED.read_text(encoding="ascii")
    if len(key) != 16 or any(c not in "0123456789abcdef" for c in key):
        raise SystemExit("Select the project again.")
    home = local(NOTES / key)
    if not local(home / "project.md").is_file():
        raise SystemExit("Project note missing. Select the project again.")
    return home


def last_ticket(home):
    cards = (p for p in home.glob("*.md") if p.stem.isascii() and p.stem.isdigit())
    last = max(cards, key=lambda p: int(p.stem), default=None)
    return local(last) if last else None


def reminder(home, last):
    paths = f".otd/{home.name}/project.md"
    if last:
        paths += f" and .otd/{home.name}/{last.name}"
    return f"For OwnTheDiff coaching only, read {paths} before resuming."


def main(action="", *args):
    if action == "start" and len(args) in (1, 2) and args[0] in ("new", "existing"):
        start(args[0], args[1] if len(args) == 2 else ROOT)
    elif action not in ("new", "current", "hook") or (args and action != "new"):
        raise SystemExit("Use start new|existing [folder], new [title], current or hook.")
    # A title is plain text on the first line, never a path.
    title = " ".join(" ".join(args).split())[:80]

    home = selected_project()
    if home is None:
        if action == "new":
            raise SystemExit("Select a project first.")
        return
    key = home.name
    last = last_ticket(home)
    if action == "new":
        if last:
            lines = last.read_text(encoding="utf-8-sig").splitlines()
            if len(lines) < 2 or lines[1].strip() not in ("Status: Done", "Status: Parked"):
                raise SystemExit(f"Continue .otd/{key}/{last.name} first.")
        number = int(last.stem) + 1 if last else 1
        last = home / f"{number:03}.md"
        with last.open("x", encoding="utf-8") as out:
            out.write(TEMPLATE.format(number=last.stem, title=title).replace(" · \n", " ·\n", 1))

    hint = reminder(home, last)
    if action == "hook":
        output = {"hookEventName": "SessionStart", "additionalContext": hint}
        print(json.dumps({"hookSpecificOutput": output}))
    else:
        print(hint)


if __name__ == "__main__":
    main(*sys.argv[1:])
