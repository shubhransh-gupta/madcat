<div align="center">

# 🐾 MadCat

**One Developer. Every Native Platform. Zero Logic Drift.**

*An agent-agnostic AI skill that takes a feature from **Figma + Jira + Remote Config** all the way to **Tech Doc, 1:1 Android/iOS/Web Implementation, Dev Test, Launch Review, Dual Builds & Slack Notification**—and triages **Firebase Crashlytics** across every codebase.*

[![Works with Claude Code](https://img.shields.io/badge/Claude_Code-Compatible-black?style=for-the-badge)](https://github.com/shubhransh-gupta/madcat)
[![Works with Cursor](https://img.shields.io/badge/Cursor-Compatible-000000?style=for-the-badge)](https://github.com/shubhransh-gupta/madcat)
[![Works with Devin](https://img.shields.io/badge/Devin-Compatible-1f6feb?style=for-the-badge)](https://github.com/shubhransh-gupta/madcat)
[![Works with Antigravity](https://img.shields.io/badge/Antigravity-Compatible-4285F4?style=for-the-badge)](https://github.com/shubhransh-gupta/madcat)

</div>

---

## Why MadCat?

Modern mobile teams are moving back to **native-first development**, where a single feature owner ships the exact same feature across **separate Android, iOS, and (optionally) Web repositories**.

The hardest part isn't writing Kotlin, Swift, or TypeScript—it's **keeping business logic 1:1 identical across codebases** while juggling Figma specs, Jira subtasks, XPC/Remote Config flags, Tech Docs, Dev Tests, Launch Reviews, dual build artifacts, and Slack updates.

**MadCat** turns any AI coding agent into your end-to-end **Cross-Platform Feature & Crash-Fix Orchestrator**.

---

## What MadCat Does

### 🚀 Workflow A: 7-Gate Agile Feature Lifecycle

```text
Figma + Jira + XPC Flags
        │
        ▼
[1] Discovery & Jira Subtasks   ──► Breaks story piece-by-piece into Agile subtasks
        │
        ▼
[2] Tech Doc & Requirements     ──► Writes Requirements, State Machine, APIs & Flags inside Tech Doc
        │
        ▼
[3] 1:1 Parity Implementation   ──► Ships identical business logic to Android + iOS (+ Web)
        │
        ▼
[4] Initiate Dev Test           ──► Runs unit/integration tests & generates Dev Test checklist
        │
        ▼
[5] Launch Review               ──► Rollout plan, kill-switch flags & Crashlytics thresholds
        │
        ▼
[6] Dual Builds & Artifacts     ──► Produces Android (.apk/.aab) + iOS (.ipa/.xcarchive) [+ Web]
        │
        ▼
[7] Slack Stakeholder Update    ──► Posts build availability, artifacts & review links to Slack
```

### 🔥 Workflow B: Bug & Firebase Crashlytics Triage
1. **Ingests existing bug PRs** and **Firebase Crashlytics stack traces** (exception, frame, breadcrumbs, XPC/Remote Config keys).
2. **Audits sibling codebases** automatically—if a crash happened on Android, MadCat checks whether the same logic bug exists on iOS (and Web).
3. **Fixes with 1:1 parity** and adds regression unit tests reproducing the Crashlytics scenario.

---

## Multi-Agent Compatibility

MadCat is written in standard `SKILL.md` + markdown format—**no vendor lock-in**:

| Agent | Parallel Execution | Install / Setup |
| :--- | :--- | :--- |
| **Claude Code** | Subagents | `git clone https://github.com/shubhransh-gupta/madcat.git ~/.claude/skills/madcat` |
| **Cursor** | Background Agents | Clone into `.cursor/skills/madcat` or `.agents/skills/madcat` |
| **Devin** | Parallel Sessions | Add repo or import `SKILL.md` as a Devin Playbook / Knowledge doc |
| **Antigravity** | Swarm / Subagents | `git clone https://github.com/shubhransh-gupta/madcat.git ~/.gemini/config/skills/madcat` |
| **Any LLM Agent** | Sequential | Point your agent to `SKILL.md` and `references/` |

---

## Quick Start

### 1. Install
Pick your agent's skills directory (example for Claude Code / Antigravity):

```bash
# Claude Code
git clone https://github.com/shubhransh-gupta/madcat.git ~/.claude/skills/madcat

# Antigravity
git clone https://github.com/shubhransh-gupta/madcat.git ~/.gemini/config/skills/madcat
```

### 2. Trigger MadCat in Your Prompt

**New Feature:**
> *"Use `madcat` for Jira `PROJ-412` (`https://figma.com/...`). Target Android (`/repos/app-android`) and iOS (`/repos/app-ios`). Use XPC flag `enable_instant_checkout` and these APIs: `POST /v1/checkout/init`, `GET /v1/checkout/status`."*

**Crashlytics Bug Fix:**
> *"Use `madcat` to analyze this Firebase Crashlytics stack trace and recent PRs `#812`, `#815`, then fix the root cause across both Android and iOS."*

---

## Repository Structure

```text
madcat/
├── SKILL.md                                 # Core 7-gate Feature & Crashlytics orchestrator
├── README.md                                # Community guide & quick start
└── references/
    ├── tech-doc-template.md                 # Tech Doc + Requirements + API & XPC Flag spec
    ├── launch-review-and-dev-test.md        # Dev Test checklist, Launch Review & Slack template
    └── crashlytics-and-pr-triage.md         # Existing PR & Firebase Crashlytics triage playbook
```

---

## Contributing & Community

Found a way to make cross-platform parity even tighter? PRs, issues, and custom platform templates are welcome!
If **MadCat** saves your team hours of context-switching, **give this repo a ⭐** so other native developers can find it.
