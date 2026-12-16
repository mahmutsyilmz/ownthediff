# OwnTheDiff

**An AI product team that won't write your code for you.**

[![CI](https://github.com/mahmutsyilmz/ownthediff/actions/workflows/ci.yml/badge.svg)](https://github.com/mahmutsyilmz/ownthediff/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Works with Claude Code, Codex and OpenCode](https://img.shields.io/badge/works%20with-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20OpenCode-6f42c1)
![No dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
[Türkçe](README.tr.md)

It's your first day on a software team, and you're the developer. You agree with product on what to deliver, defend your technical decisions and prove your change with working code. Your coding assistant plays four teammates, switching roles as the conversation moves.

AI assistants make it easy to ship code you can't explain. OwnTheDiff turns that around. You write the code. The team asks the questions a real team would ask, and nothing gets accepted until the evidence is real.

![A learner starts a cafeteria project, gets a ticket, claims it's done, and the Senior Developer asks for the one input that exposes the bug](docs/demo.gif)

<sub>A real Claude Code session with Sonnet 5.5, replayed from its log. The learner's code had a deliberate `>=` bug.</sub>

## Quick start

```bash
git clone https://github.com/mahmutsyilmz/ownthediff.git
cd ownthediff
```

Open your coding CLI in this folder and type one command in the chat:

| Tool | Start | Resume |
| --- | --- | --- |
| Claude Code | `/otd` | `/otd continue` |
| Codex | `$otd` | `$otd continue` |
| OpenCode | `/otd` | `/otd continue` |

> **Product Manager** · Shall we build a new project or continue an existing one? An idea, a folder path or "this folder" is enough.

From then on, just talk. You don't need to pick a role, remember ticket numbers or type a command each turn. Talk in any language: the team answers in yours.

## Meet the team

| Role | Helps you with |
| --- | --- |
| **Product Manager** | Why this matters, what to build first, deadlines, stand-ups |
| **Business Analyst** | What a rule really means, edge cases, conflicting requirements |
| **Product Owner** | Today's ticket, scope, acceptance examples, parking work |
| **Senior Developer** | Design trade-offs, debugging, hints, test design, pairing, code review |

## What a session looks like

> **You** · I have a demo tomorrow. Should I build the waiting list or email notifications?
>
> **Product Manager** · Let's show that a freed-up ticket can go to someone else. Waiting list first. We can show who gets the seat without email.
>
> **You** · What if two people join the list at the same time?
>
> **Business Analyst** · For this example, the order of registration decides. Even if the clock shows the same time, whoever was saved first gets the ticket. The other keeps their place.
>
> **You** · OK, what do you need from me today?
>
> **Product Owner** · **Reassign a cancelled ticket**. With two people waiting, one cancellation gives a ticket to the first person only. With nobody waiting, the seat goes back on sale. Notifications are out of scope.
>
> **You** · I'll remove the first person from the list and assign the ticket to them.
>
> **Senior Developer** · If saving the ticket fails after you remove them from the list, that person loses both the ticket and their place. How would you show that in your own code?

You can say "give me a hint", "let's pair on this", "let's rehearse the stand-up", "review my diff" or "let's demo". Push back on a review finding with a test. Asking for the full solution never blocks delivery: you'll prove you can apply the same skill on your own with a fresh example.

## Two ways to start

**A new project.** "Food goes to waste at my university cafeteria every day. I want to build something about it." The Product Manager pins down the first user, the problem and how you'll know it worked. You agree on a small first release. The Product Owner hands you the first ticket with acceptance examples. You choose the technology and the approach. No idea yet? Say "I'm learning backend, suggest two projects." An empty folder is enough for the first task.

**An existing project.** "I left the reservation check half-done in `~/projects/tickets`. Let's continue from there." The assistant reads the code, tests and local changes it can access, and tells you which file each observation comes from. It starts from the unfinished work and adds behavior that must be preserved to the ticket. Opening a project never changes product code.

## What you practice

- Turning a vague idea into one user, one problem and one small release
- Finding the edge case before it becomes a bug
- Writing acceptance examples and tests that would catch a wrong solution
- Defending a design choice with evidence instead of opinion
- Taking and pushing back on code review
- Giving a clear stand-up and a clean PR summary
- Applying a skill again, without help, under new conditions

## How it's different

| | Builds the software | You write the code | Product and analysis roles | Accepts work only on real evidence |
| --- | --- | --- | --- | --- |
| Multi-agent dev teams (ChatDev, MetaGPT, BMAD) | AI | — | ✓ | — |
| AI tutors and mentor modes | You | ✓ | — | — |
| **OwnTheDiff** | **You** | **✓** | **✓** | **✓** |

Multi-agent frameworks simulate a team so the AI can do the work. OwnTheDiff simulates a team so *you* can learn to do the work.

## How it works

OwnTheDiff is a set of [Agent Skills](.agents/skills/) plus a small, dependency-free Python helper. There is no server, no account and no package to install.

```
.agents/skills/
  otd/            Entry skill: routing, shared rules, local memory
    SKILL.md
    team.md       Sample conversation that shows role hand-offs
    ticket.py     Creates project notes and numbered tickets
    hooks.py      Read-only reminders at session start, on prompts and after edits
  otd-pm/         Product Manager
  otd-analyst/    Business Analyst
  otd-owner/      Product Owner
  otd-senior/     Senior Developer
  otd-review/     Code review, demo and the independent attempt
.claude/  .codex/  .opencode/   Thin adapters for each CLI
```

Every project folder gets its own `.otd/<id>/` directory inside OwnTheDiff. `project.md` holds the goal, the work order and team decisions. Numbered tickets such as `001.md` keep the rationale, test evidence, help received and the next step. Use a different folder path for each project, and give the same path to come back to one. You can start in one CLI and continue in another.

**Privacy.** Notes stay on your machine and are ignored by Git. Don't put secrets or personal data in them. Whatever your assistant reads may be sent to its model provider.

## Requirements

- One of [Claude Code](https://docs.anthropic.com/en/docs/claude-code), [Codex CLI](https://github.com/openai/codex) or [OpenCode](https://opencode.ai)
- Python 3.9 or newer, with write access to this folder

### Troubleshooting

- **The assistant doesn't remember my project.** Hooks need your CLI to trust this folder. Without hooks, `/otd continue` still works: the skill reads the notes itself.
- **`python3` is not found on Windows.** Install Python from [python.org](https://www.python.org/downloads/) or turn off the Microsoft Store alias for `python3` in *Settings › Apps › Advanced app settings › App execution aliases*.

## Contributing

Ideas, bug reports, transcripts of the team behaving badly, new CLI adapters and translations are all welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md). Please follow our [Code of Conduct](CODE_OF_CONDUCT.md).

## License

[MIT](LICENSE)
