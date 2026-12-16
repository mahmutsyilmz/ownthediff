# Contributing to OwnTheDiff

Thanks for helping. OwnTheDiff is mostly prompts, so a good contribution is often a sentence, not a feature. This guide explains what's useful, how the repository is laid out and how to show that a change makes the team behave better.

## Ways to help

- **Report bad coaching.** The team gave away the answer, invented a test result, forgot a decision or nagged you. Open a [coaching feedback issue](../../issues/new?template=coaching_feedback.yml) with a short, anonymized excerpt.
- **Fix a bug** in `ticket.py`, `hooks.py` or a CLI adapter.
- **Improve a role.** Tighten a skill so the role behaves better in a situation you can reproduce.
- **Add a CLI adapter** for another coding assistant that supports Agent Skills or hooks.
- **Add hook phrases** in your language so wrap-up, review and stand-up reminders fire for you.
- **Translate** the README.

For anything large, such as a new role, a new note format or a change to how notes are stored, open an issue first so we can agree on the direction.

## Repository layout

| Path | What it is |
| --- | --- |
| `.agents/skills/otd/SKILL.md` | Entry skill: first contact, role routing, shared rules, local memory |
| `.agents/skills/otd/team.md` | Sample conversation that teaches the tone of hand-offs |
| `.agents/skills/otd-*/SKILL.md` | One skill per role |
| `.agents/skills/otd/ticket.py` | CLI that creates `.otd/<id>/project.md` and numbered tickets |
| `.agents/skills/otd/hooks.py` | Read-only reminders, shared by every CLI adapter |
| `.claude/`, `.codex/`, `.opencode/` | Thin adapters: a command and hook wiring per CLI |
| `tests/` | Standard-library tests for the helpers and repository conventions |

Policy lives in Python and in the skills. Adapters stay thin: if you find yourself writing logic in `otd.js` or a JSON file, it probably belongs in `hooks.py`.

## Writing skills

Skills are instructions for a model, so clarity beats completeness.

- **Short, imperative sentences.** "Ask one question." rather than "It may be helpful to ask a question."
- **Say what to do, then the boundary.** Every rule should be checkable in a transcript.
- **Use concrete examples** with real inputs, like the 13:59 / 14:00 / 14:01 time-limit example. Abstract advice gets ignored.
- **Don't duplicate rules.** Shared rules live in `otd/SKILL.md`. Role skills link to it.
- **Keep the frontmatter valid.** `name` must match the folder name. `description` must say when to use the skill and stay under 1024 characters.
- **Write in English.** The team still answers in the learner's language.

## Showing that a prompt change works

Prompt changes can't be unit-tested, so we review them with transcripts.

1. Pick a situation the change is meant to fix and write down the learner messages.
2. Run the conversation before and after your change, ideally with two different models or CLIs.
3. Put short excerpts of both in the pull request. Point out the turn where behavior changed.
4. Check that you didn't break a neighbor: the role should still hand off correctly and still keep notes.

## Development setup

You only need Python 3.9 or newer. There are no dependencies.

```bash
python -m unittest discover -s tests -v
```

The tests copy the helpers into a temporary folder, so they never touch your own `.otd/` notes. CI runs them on Linux, macOS and Windows with every supported Python version.

Code style:

- Standard library only. Python 3.9 compatible.
- Never open a path that came from a tool event or a note. `hooks.py` compares names only.
- A hook must never interrupt the learner. Fail silently and print nothing.
- Never store raw prompts, patches or tool output.

## Pull requests

- Keep each pull request to one change.
- Fill in the [pull request template](.github/PULL_REQUEST_TEMPLATE.md).
- Add a line under `Unreleased` in [CHANGELOG.md](CHANGELOG.md) for anything a user would notice.
- Make sure `python -m unittest discover -s tests` passes.

By contributing, you agree that your contributions are licensed under the [MIT License](LICENSE) and that you will follow the [Code of Conduct](CODE_OF_CONDUCT.md).
