---
name: madcat
description: >-
  MadCat: End-to-end Agile feature and Crashlytics bug-fix lifecycle skill for a
  single developer shipping identical business logic across separate Android,
  iOS, and optional Web codebases. Works with any AI coding agent (Claude Code,
  Cursor, Devin, Antigravity, etc.). Use when building a cross-platform feature
  (Figma, Jira, XPC/Remote Config flags, Tech Doc, parity implementation, Dev
  Test, Launch Review, dual builds/artifacts, Slack stakeholder notification) or
  fixing Firebase Crashlytics / bug PRs across native platforms.
---

# MadCat — Cross-Platform Feature & Crash-Fix Lifecycle

Use this skill when a single developer owns a feature or bug fix across **separate native codebases** (**Android** and **iOS**, plus **Web** if requested) with **centralized business logic** and **1:1 API/logic parity**.

> **Agent Execution Mode (Parallel or Sequential):**
> - **Parallel (Recommended if supported):** If your agent supports parallel workers/subagents (e.g., Claude Code subagents, Cursor background agents, Devin sessions, or Antigravity Swarm), act as **Coordinator** and spawn one worker per target codebase (`android-dev`, `ios-dev`, optional `web-dev`) from the same Technical Doc.
> - **Sequential:** If running in a single-agent session, execute each platform one after another using the exact same Technical Doc and parity checklist.

---

## Step 0: Intake & Setup

Before taking action, confirm (or extract from the user's prompt):
1. **Mode**:
   - **Feature Lifecycle** (new feature / story) -> go to **Workflow A**.
   - **Bug / Crash Fix Lifecycle** (Crashlytics / existing PRs) -> go to **Workflow B**.
2. **Target Codebases & Paths**:
   - Android repo path (e.g., Kotlin/Gradle)
   - iOS repo path (e.g., Swift/Xcode)
   - Web repo path *(optional — include only if requested)*
3. **Centralized API & Logic Contract**:
   - Exact API endpoints, request/response schemas, and business rules specified by the user.
4. **Connected Tools / Integrations**:
   - Check available tools, MCP servers, or CLIs (Jira, Figma, Firebase Crashlytics, Slack, GitHub). If any integration is not connected, ask the user for exports/links or output ready-to-use payloads/messages.
5. **PR-First Git Rule & IDE Setup**:
   - **Never push directly to `main`/`master`** in any target repo. Always create a `feat/<slug>` or `fix/<slug>` branch and open a Pull Request.
   - Use [ide-and-codegen.md](./references/ide-and-codegen.md) for `madcat init`, `madcat codegen`, Xcode/Android Studio bridges, visual diffing, and launching **MadCat Mission Control** (`madcat ui`).

---

## Workflow A: Full Agile Feature Lifecycle

Follow these 7 gates in order. Do not skip gates without user confirmation.

### Gate 1: Discovery & Jira Subtask Breakdown
1. **Analyze Inputs**:
   - **Figma**: Inspect screens, component states (loading, empty, error, success), copy, and assets.
   - **Jira**: Read the parent Epic/Story, acceptance criteria, and edge cases.
   - **XPC / Remote Config Flags**: Identify all feature flags, kill switches, rollout percentages, and experiment keys needed across Android, iOS (and Web).
2. **Decompose & Create Jira Subtasks**:
   - Break the story down piece-by-piece into Agile subtasks (e.g., *Tech Doc & API Contract*, *XPC/Remote Config Setup*, *Android Implementation*, *iOS Implementation*, *[Web Implementation]*, *Dev Test & QA*, *Launch Review & Release*).
   - Create the subtasks on Jira (via Jira MCP/CLI/API if available, or output ready-to-import Jira payloads if not connected) and link them to the parent story.

### Gate 2: Technical Doc & Requirements
1. Create a **Technical Doc** using [tech-doc-template.md](./references/tech-doc-template.md).
2. Write the **Requirements** section *inside* the Technical Doc first:
   - Functional & non-functional requirements
   - Centralized business logic spec (state machine, validation, caching, retry/error mapping)
   - Exact API call contracts (matching the user-provided APIs)
   - XPC / Remote Config flag table (flag key, type, default value, fallback behavior)
   - Platform parity matrix (Android vs. iOS vs. optional Web)
3. Get user sign-off on the Technical Doc before writing application code.

### Gate 3: Parity Implementation Across Target Codebases
Implement the feature across each target repo (in parallel workers if supported, or sequentially) from the **exact same Technical Doc & API spec**:
1. **Platform Ownership**:
   - `android-dev`: Android repo path, feature branch, business logic, UI, and unit tests.
   - `ios-dev`: iOS repo path, feature branch, business logic, UI, and unit tests.
   - `web-dev` *(only if Web is requested)*: Web repo path, feature branch, business logic, UI, and unit tests.
2. **Centralized Logic Parity**:
   - Mirror the exact state transitions, edge-case guards, API payloads, error codes, and Remote Config/XPC flag checks across all target platforms.
   - Keep UI idiomatic per platform (Jetpack Compose/XML on Android, SwiftUI/UIKit on iOS, React/TS on Web), but **never diverge** on business rules, API sequencing, or flag evaluation.
3. **Parity Self-Audit & Contract Codegen**:
   - Optionally generate 1:1 Kotlin, Swift, and TypeScript contracts from `madcat.spec.json` via `./bin/madcat codegen --spec madcat.spec.json --out generated`.
   - Diff the business-logic layers side-by-side (Android vs. iOS [+ Web]) or inspect them in **MadCat Mission Control** (`./bin/madcat ui`) to verify 1:1 parity.

### Gate 4: Automated Unit & UI Tests + Mandatory Rerun Gate (Hard Blocker)
Once implementation is complete, **do not proceed to Gate 5 (Launch Review), Gate 6 (Builds), or Gate 7 (Slack)** until all automated unit and UI tests are written, executed, and passing:

1. **Write Automated Unit Test Cases (All Target Platforms)**:
   - Cover 100% of the centralized business logic, state machine transitions, API request/response mocks, error/retry handling, and all XPC / Remote Config flag states (`ON` / `OFF` / malformed fallback).
   - **Android**: JUnit / KotlinTest / MockK unit tests.
   - **iOS**: XCTest / Swift Testing unit tests.
   - **Web** *(if enabled)*: Jest / Vitest unit tests.
2. **Write Automated UI Test Cases (All Target Platforms)**:
   - Cover every key Figma screen, user interaction, loading/empty/error/success state, and flag-gated UI path:
   - **iOS**: **XCUITest** (`XCUIApplication`, accessibility identifiers, end-to-end UI assertions).
   - **Android**: **Android UI Tests** (Jetpack Compose `createComposeRule` / Espresso / UIAutomator).
   - **Web** *(if enabled)*: **Web UI / E2E Tests** (Playwright / Cypress / React Testing Library).
3. **Execute & Rerun All Test Suites**:
   - Run every unit test suite and every UI test suite (**iOS XCUITest**, **Android UI tests**, and **Web UI tests** if enabled)—directly via `./bin/madcat xcode test` / `./bin/madcat android test` or platform test runners.
   - Optionally run **Visual Figma-to-Simulator Diffing** (`./bin/madcat visual-diff`) on captured screenshots.
   - **Self-Healing UI Tests:** If an `XCUITest`, Compose UI, or Playwright test fails due to an intentional Figma copy/layout update (not a logic regression), update the selector/assertion and **rerun** the full unit + UI test suite until **all suites pass with zero failures**.
4. **Record Dev Test Evidence & Gate Check**:
   - Complete the Dev Test Plan / Checklist and Execution Log in [launch-review-and-dev-test.md](./references/launch-review-and-dev-test.md) with exact commands and pass counts.
   - **Hard Gate:** Only after all unit tests and UI tests (XCUITest, Android UI, Web UI) have been executed and verified green may you trigger **Gate 5 (Launch Review)**, **Gate 6 (Dual Builds & Artifacts)**, and **Gate 7 (Slack Notification)**.

### Gate 5: Launch Review
As soon as the Dev Test is created and passing:
1. Write the **Launch Review** document using [launch-review-and-dev-test.md](./references/launch-review-and-dev-test.md):
   - Feature summary, Jira & Tech Doc links
   - Dev Test evidence & parity verification
   - XPC / Remote Config rollout & instant-rollback (kill-switch) plan
   - Firebase Crashlytics & alerting thresholds
   - Stakeholder sign-off checklist

### Gate 6: Dual Builds & Artifacts
Once the Launch Review is complete:
1. Build each target platform (in parallel if supported, or sequentially) and produce **distinct artifacts**:
   - **Android**: e.g., `./gradlew assembleDebug` / `bundleRelease` -> record exact `.apk` / `.aab` artifact path.
   - **iOS**: e.g., `xcodebuild archive` / `xcodebuild build` -> record exact `.ipa` / `.xcarchive` artifact path.
   - **Web** *(if enabled)*: e.g., `npm run build` -> record `dist/` / bundle artifact path.
2. Verify all builds succeed cleanly and artifacts exist at their output paths.

### Gate 7: Slack Stakeholder Notification
As soon as the builds and artifacts are ready:
1. Post a notification in **Slack** (via Slack MCP/webhook/CLI if available, or draft the exact Slack message if not connected) to inform relevant stakeholders using the Slack template in [launch-review-and-dev-test.md](./references/launch-review-and-dev-test.md):
   - Feature name & Jira ticket link
   - Build availability & artifact locations (Android + iOS [+ Web])
   - XPC / Remote Config flag keys
   - Links to Technical Doc, Dev Test, and Launch Review

---

## Workflow B: Bug & Firebase Crashlytics Fix Lifecycle

Use this workflow when fixing bugs or production crashes. See [crashlytics-and-pr-triage.md](./references/crashlytics-and-pr-triage.md) for the full checklist.

1. **Ingest Context**:
   - Fetch/read **existing PRs** for related bug cases (to understand past patterns, regressions, and conventions).
   - Fetch/read **Firebase Crashlytics** issue data and **analyze the full stack trace** (exception type, thread, OS/app version, breadcrumbs, custom keys/XPC flags).
2. **Root-Cause & Cross-Platform Check**:
   - Pinpoint the failing line and condition.
   - Audit **all target codebases** (Android, iOS, and Web if applicable) to check if the same business-logic bug exists in sibling platforms.
3. **Fix with Parity**:
   - Apply the identical root-cause fix in the centralized business logic across all affected codebases.
   - Add regression unit tests reproducing the Crashlytics stack trace scenario on each fixed platform.
4. **Verify, Build & Notify**:
   - Confirm tests pass on all platforms, generate updated build artifacts if requested, and summarize the Crashlytics root cause + PR links for stakeholders.
