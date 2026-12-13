# Technical Doc & Requirements Template

Use this template in **Gate 2** of Workflow A. Write the **Requirements** inside this document before starting implementation.

---

## 1. Overview & Links
- **Feature Name**: `<Feature Name>`
- **Owner**: `<Single Feature Developer>`
- **Target Platforms**: `[x] Android  [x] iOS  [ ] Web`
- **Jira Epic / Story**: `<JIRA-KEY>`
- **Figma**: `<Figma URL>`
- **Jira Subtasks Created**:
  - `<JIRA-SUBTASK-1>`: Tech Doc & Requirements
  - `<JIRA-SUBTASK-2>`: Android Implementation
  - `<JIRA-SUBTASK-3>`: iOS Implementation
  - `<JIRA-SUBTASK-4>`: Dev Test & Launch Review

## 2. Requirements (Inside Tech Doc)
### 2.1 Functional Requirements
- **FR-1**: `<User-facing behavior mapped to Figma screen/flow>`
- **FR-2**: `<Edge cases: offline, empty state, timeout, permission denied>`

### 2.2 Non-Functional Requirements
- **Latency / Performance**: `<e.g., API timeout, caching>`
- **Observability / Analytics**: `<Event names & properties — identical across platforms>`
- **Security / Privacy**: `<Auth headers, PII handling>`

## 3. Centralized Business Logic Specification (1:1 Parity)
Define the exact logic that MUST be identical across Android, iOS (and Web):
- **State Machine**: `Idle -> Loading -> Success(data) | Error(code, message)`
- **Validation Rules**: `<Exact field rules, regex, min/max>`
- **Error Mapping**: `<HTTP/API error code -> User-facing behavior>`

## 4. API Contracts
*(Populate with the exact API calls specified by the user.)*

| Step | Method & Endpoint | Request Payload | Response Schema | Error Handling |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `POST /api/...` | `{ ... }` | `{ ... }` | Retry / Fallback |

## 5. XPC / Remote Config Flags
| Flag Key | Type | Default (Safe Fallback) | Purpose / Rollout Behavior |
| :--- | :--- | :--- | :--- |
| `enable_<feature>` | `boolean` | `false` | Master kill switch |
| `<feature>_config` | `json` | `{}` | Dynamic thresholds / copy |

## 6. Target Codebase Mapping
| Layer | Android (`<repo>`) | iOS (`<repo>`) | Web (`<repo>`, optional) |
| :--- | :--- | :--- | :--- |
| Business Logic / UseCase | `<path/Class.kt>` | `<path/Class.swift>` | `<path/file.ts>` |
| API / Repository | `<path/Repo.kt>` | `<path/Repo.swift>` | `<path/api.ts>` |
| UI / ViewModel | `<path/Screen.kt>` | `<path/View.swift>` | `<path/Component.tsx>` |
| Unit Tests | `<path/Test.kt>` | `<path/Tests.swift>` | `<path/file.test.ts>` |
