# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- **The assistant now writes the code, and the junior owns it.** The junior decides the rule, the approach and the cases; the assistant writes the code and tests as the **Coding assistant** and asks for predictions before running them. Nothing is accepted until the junior walks the team through the diff in their own words.
- Tickets have a Diff section: files the assistant changed, choices it made on its own and the junior's walk-through. Help received is now recorded as help understanding.
- The independent attempt asks the junior to specify a change for a new condition and review the result without hints. On request, the Senior Developer runs a review drill with one realistic defect.
- The README, the Turkish README and the coaching feedback form describe the new model, and the demo GIF was re-recorded from a real Sonnet session that uses it.

### Fixed

- Claude Code hooks no longer fail after the assistant changes directory into the learner's project. They now locate `hooks.py` through `$CLAUDE_PROJECT_DIR`.

## [0.1.0] - 2026-12-16

First public release.

### Added

- Entry skill with five roles: Product Manager, Business Analyst, Product Owner, Senior Developer, and Review and demo.
- Local project notes and numbered tickets via `ticket.py`.
- Read-only reminders for Claude Code, Codex and OpenCode via `hooks.py`, with wrap-up, review and stand-up phrases in English and Turkish.
- English README, with a Turkish version in `README.tr.md`.
- MIT license, contributing guide, code of conduct and security policy.
- Issue and pull request templates.
- Standard-library test suite and GitHub Actions CI on Linux, macOS and Windows.

### Changed after a simulated two-day session

- The team keeps the notes silently: no helper commands or note paths in chat, no asking permission, never asking the learner to edit `.otd`.
- `project.md` is filled as decisions settle, and the Product Manager section is complete before the first ticket.
- A new ticket is always shown as a card in chat, with a boundary case among its acceptance examples.
- Files the assistant writes are recorded under AI help.
- Only the four team role names are used, and code findings belong to the Senior Developer.
- Stand-up rehearsals let the learner speak first. Reviews give the triggering input before the answer when the learner could find it.
- In fictional projects the product side decides product rules as assumptions instead of handing them to the learner.
- Ticket template: `Skill:` is now `Learning goal:`, and the AI help and independent attempt fields say what belongs in them.
- "Done", "close the ticket", "bitti" and "kapatalım" now trigger the review reminder.

### Changed after a real Claude Code session with Sonnet

- `ticket.py new` accepts an optional title.
- A ticket is set to `Done` only after every evidence row and the handoff reflect the latest observation.
- The independent attempt is offered in the same reply that closes a ticket.
