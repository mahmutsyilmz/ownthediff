# Security Policy

## Supported versions

Only the latest release on the `main` branch receives fixes.

## Reporting a vulnerability

Please don't open a public issue for security problems. Use GitHub's [private vulnerability reporting](https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing-information-about-vulnerabilities/privately-reporting-a-security-vulnerability) on this repository instead. Include the steps to reproduce, the CLI and operating system you used, and what an attacker could achieve.

You can expect an acknowledgement within a week. We'll keep you updated until the issue is fixed and credit you in the release notes unless you'd rather stay anonymous.

## What's in scope

OwnTheDiff runs local Python whenever your coding assistant fires a hook. We're especially interested in:

- A crafted prompt, tool event, project note or folder name that makes `hooks.py` or `ticket.py` read, write or execute something outside `.otd/`
- Notes leaking raw prompts, patches, tool output or secrets
- A hook that blocks, crashes or slows down the learner's session
- Skill instructions that lead an assistant to run commands, change files or publish anything the learner didn't ask for

## Out of scope

- Behavior of the coding assistants themselves (Claude Code, Codex, OpenCode) or their model providers
- Content you choose to send to your assistant's model provider
