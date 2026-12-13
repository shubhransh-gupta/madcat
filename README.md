# Cross-Platform Feature & Crash-Fix Lifecycle Skill

An agent-agnostic skill for teams where a single developer owns a feature or crash fix across **separate Android, iOS, and optional Web codebases** with **centralized business logic** and **1:1 API/logic parity**.

Compatible with **Claude Code**, **Cursor**, **Devin**, **Antigravity**, and any LLM coding agent that reads `SKILL.md` / markdown instructions.

## Included Files
- `SKILL.md` — Main 7-gate Agile Feature Lifecycle & Crashlytics Bug-Fix Lifecycle orchestrator (supports parallel subagents/workers or sequential execution)
- `references/tech-doc-template.md` — Technical Doc + internal Requirements + API contract + XPC/Remote Config flag templates
- `references/launch-review-and-dev-test.md` — Dev Test checklist, Launch Review, and Slack stakeholder notification templates
- `references/crashlytics-and-pr-triage.md` — Existing PR & Firebase Crashlytics stack-trace triage playbook

## Installation

### Claude Code / Codex / Open-Standard Agents
```bash
git clone https://github.com/shubhransh-gupta/cross-platform-feature-lifecycle.git ~/.claude/skills/cross-platform-feature-lifecycle
```

### Cursor
Clone into your project's `.cursor/skills/` or `.agents/skills/` directory, or reference `SKILL.md` in `.cursorrules` / Cursor Rules.

### Devin
Add the repository or paste `SKILL.md` as a Devin Playbook / Knowledge doc.

### Antigravity
```bash
git clone https://github.com/shubhransh-gupta/cross-platform-feature-lifecycle.git ~/.gemini/config/skills/cross-platform-feature-lifecycle
```
