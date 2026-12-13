---
name: cross-platform-feature-lifecycle
description: >-
  End-to-end Agile feature and Crashlytics bug-fix lifecycle skill for a single
  developer shipping identical business logic across separate Android, iOS, and
  optional Web codebases. Use when building a cross-platform feature (Figma, Jira,
  XPC/Remote Config flags, Tech Doc, parity implementation, Dev Test, Launch
  Review, dual builds/artifacts, Slack stakeholder notification) or fixing
  Firebase Crashlytics / bug PRs across native platforms.
---

# Cross-Platform Feature & Crash-Fix Lifecycle (Swarm-Enabled)

Use this skill when a single developer (acting as **Swarm Coordinator**) owns a feature or bug fix across **separate native codebases** (**Android** and **iOS**, plus **Web** if requested) with **centralized business logic** and **1:1 API/logic parity**.

This skill uses the **Swarm** plugin (`swarm` tool) to run platform workers in parallel on a shared message board while keeping the Tech Doc, API contracts, parity audit, Launch Review, and Slack notification centralized.

---

## Step 0: Intake & Swarm Initialization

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
   - Check available MCP tools, CLIs, or ask the user to paste links/exports if an integration (Jira, Figma, Firebase Crashlytics, Slack, GitHub) is not connected.
5. **Initialize Swarm**:
   - Call `swarm` with `action: "title"` to name the swarm (e.g., `<JIRA-KEY>: <Feature Name>`).
   - Spawn platform workers only when ready for parallel work (Gate 3 / Workflow B Step 2), using `workspace: "inherit"` when they target separate repo directories (or `workspace: "share"` if two workers edit the same repo).

---

## Workflow A: Full Agile Feature Lifecycle

Follow these 7 gates in order. Do not skip gates without user confirmation.

### Gate 1: Discovery & Jira Subtask Breakdown (Coordinator)
1. **Analyze Inputs**:
   - **Figma**: Inspect screens, component states (loading, empty, error, success), copy, and assets.
   - **Jira**: Read the parent Epic/Story, acceptance criteria, and edge cases.
   - **XPC / Remote Config Flags**: Identify all feature flags, kill switches, rollout percentages, and experiment keys needed across Android, iOS (and Web).
2. **Decompose & Create Jira Subtasks**:
   - Break the story down piece-by-piece into Agile subtasks (e.g., *Tech Doc & API Contract*, *XPC/Remote Config Setup*, *Android Implementation*, *iOS Implementation*, *[Web Implementation]*, *Dev Test & QA*, *Launch Review & Release*).
   - Create the subtasks on Jira (via Jira MCP/CLI if available, or output ready-to-import Jira payloads if not connected) and link them to the parent story.

### Gate 2: Technical Doc & Requirements (Coordinator)
1. Create a **Technical Doc** using [tech-doc-template.md](./references/tech-doc-template.md).
2. Write the **Requirements** section *inside* the Technical Doc first:
   - Functional & non-functional requirements
   - Centralized business logic spec (state machine, validation, caching, retry/error mapping)
   - Exact API call contracts (matching the user-provided APIs)
   - XPC / Remote Config flag table (flag key, type, default value, fallback behavior)
   - Platform parity matrix (Android vs. iOS vs. optional Web)
3. Get user sign-off on the Technical Doc before spawning implementation workers.

### Gate 3: Parallel Parity Implementation via Swarm
Spawn platform workers via `swarm` (`action: "add"`) so Android, iOS (and optional Web) are built in parallel from the **exact same Technical Doc & API spec**:
1. **Spawn Workers**:
   - `android-dev`: Owns the Android repo path, branch, business logic, UI, and unit tests.
   - `ios-dev`: Owns the iOS repo path, branch, business logic, UI, and unit tests.
   - `web-dev` *(only if Web is requested)*: Owns the Web repo path, branch, business logic, UI, and unit tests.
   - Include the exact Tech Doc path, centralized API contracts, XPC/Remote Config keys, and target repo path in each worker's `brief`.
2. **Centralized Logic Parity**:
   - Workers must mirror the exact state transitions, edge-case guards, API payloads, error codes, and Remote Config/XPC flag checks.
   - Keep UI idiomatic per platform (Jetpack Compose/XML on Android, SwiftUI/UIKit on iOS, React/TS on Web), but **never diverge** on business rules, API sequencing, or flag evaluation.
3. **Coordinator Parity Audit**:
   - Once workers report completion on the Swarm board, diff their business-logic layers side-by-side to verify 1:1 parity.

### Gate 4: Initiate Dev Test (Workers + Coordinator)
Once implementation is complete:
1. Instruct `android-dev`, `ios-dev` (and `web-dev` if active) to run their platform unit/integration tests covering the centralized business logic, API mocks, and XPC flag states (`ON` / `OFF` / fallback) and report exact test outputs on the board.
2. Generate the **Dev Test Plan / Checklist** using [launch-review-and-dev-test.md](./references/launch-review-and-dev-test.md) and initiate the dev test run/handoff.

### Gate 5: Launch Review (Coordinator)
As soon as the Dev Test is created and passing:
1. Write the **Launch Review** document using [launch-review-and-dev-test.md](./references/launch-review-and-dev-test.md):
   - Feature summary, Jira & Tech Doc links
   - Dev Test evidence & parity verification
   - XPC / Remote Config rollout & instant-rollback (kill-switch) plan
   - Firebase Crashlytics & alerting thresholds
   - Stakeholder sign-off checklist

### Gate 6: Dual Builds & Artifacts via Swarm
Once the Launch Review is complete:
1. Have `android-dev` and `ios-dev` (and `web-dev` if active) build in parallel and return **distinct artifacts**:
   - **Android** (`android-dev`): e.g., `./gradlew assembleDebug` / `bundleRelease` -> report exact `.apk` / `.aab` artifact path.
   - **iOS** (`ios-dev`): e.g., `xcodebuild archive` / `xcodebuild build` -> report exact `.ipa` / `.xcarchive` artifact path.
   - **Web** (`web-dev`, *if enabled*): e.g., `npm run build` -> report `dist/` / bundle artifact path.
2. Verify all builds succeed cleanly and artifacts exist at their output paths. Once verified, clean up finished workers with `swarm` (`action: "kill"`).

### Gate 7: Slack Stakeholder Notification (Coordinator)
As soon as the builds and artifacts are ready:
1. Post a notification in **Slack** (via Slack MCP/webhook/CLI if available, or draft the exact Slack message if not connected) to inform relevant stakeholders using the Slack template in [launch-review-and-dev-test.md](./references/launch-review-and-dev-test.md):
   - Feature name & Jira ticket link
   - Build availability & artifact locations (Android + iOS [+ Web])
   - XPC / Remote Config flag keys
   - Links to Technical Doc, Dev Test, and Launch Review

---

## Workflow B: Bug & Firebase Crashlytics Fix Lifecycle (Swarm)

Use this workflow when fixing bugs or production crashes. See [crashlytics-and-pr-triage.md](./references/crashlytics-and-pr-triage.md) for the full checklist.

1. **Ingest Context (Coordinator)**:
   - Fetch/read **existing PRs** for related bug cases (to understand past patterns, regressions, and conventions).
   - Fetch/read **Firebase Crashlytics** issue data and **analyze the full stack trace** (exception type, thread, OS/app version, breadcrumbs, custom keys/XPC flags).
2. **Root-Cause & Cross-Platform Check (Swarm)**:
   - Set `swarm` `action: "title"` (e.g., `Crashfix: <Crashlytics Issue>`).
   - Pinpoint the failing line and condition, then spawn `android-dev` and `ios-dev` (and `web-dev` if applicable) via `swarm` (`action: "add"`) to audit whether the same business-logic bug exists in each sibling codebase.
3. **Fix with Parity (Workers)**:
   - Each affected worker applies the identical root-cause fix in the centralized business logic and adds regression unit tests reproducing the Crashlytics stack trace scenario.
4. **Verify, Build & Notify (Coordinator)**:
   - Confirm tests pass on all platforms, generate updated build artifacts if requested, kill finished workers (`swarm` `action: "kill"`), and summarize the Crashlytics root cause + PR links for stakeholders.
