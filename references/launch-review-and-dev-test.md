# Dev Test, Launch Review & Slack Notification Templates

Use these templates in **Gates 4, 5, and 7** of Workflow A.

---

## 1. Dev Test Plan, Automated Suites & Rerun Log (Gate 4 — Hard Blocker)
> **Rule:** Gates 5, 6, and 7 MUST NOT be triggered until all Unit and UI test suites below are written, rerun, and passing.

- **Jira Story**: `<JIRA-KEY>`
- **XPC / Remote Config States Tested**:
  - [ ] Flag `OFF` (legacy behavior intact, no crashes)
  - [ ] Flag `ON` (happy path + all Figma states)
  - [ ] Malformed / fallback config
- **Automated Test Coverage**:
  - [ ] **Android Unit Tests** (business logic, API mocks, XPC flags)
  - [ ] **Android UI Tests** (Compose UI Test / Espresso covering Figma flows)
  - [ ] **iOS Unit Tests** (XCTest / Swift Testing for business logic & API mocks)
  - [ ] **iOS XCUITests** (`XCUIApplication` end-to-end UI flows & states)
  - [ ] **Web Unit & UI/E2E Tests** *(if enabled)* (Vitest/Jest + Playwright/Cypress)
- **Parity & API Verification**:
  - [ ] Android and iOS execute identical API sequences and payloads
  - [ ] Error / timeout / retry handling behaves identically on both platforms

### Mandatory Test Execution & Rerun Log
| Platform | Suite Type | Exact Command Run | Rerun Count | Result (Passed / Failed) |
| :--- | :--- | :--- | :--- | :--- |
| Android | Unit Tests | `./gradlew testDebugUnitTest` | `<n>` | `<status>` |
| Android | UI Tests | `./gradlew connectedDebugAndroidTest` | `<n>` | `<status>` |
| iOS | Unit Tests | `xcodebuild test -scheme <Scheme> -only-testing:<UnitTarget>` | `<n>` | `<status>` |
| iOS | XCUITest | `xcodebuild test -scheme <Scheme> -only-testing:<UITarget>` | `<n>` | `<status>` |
| Web *(opt.)* | Unit + UI/E2E | `npm test && npx playwright test` | `<n>` | `<status>` |

---

## 2. Launch Review Template (Gate 5)
- **Feature**: `<Feature Name>` (`<JIRA-KEY>`)
- **Tech Doc**: `<Link>`
- **Dev Test Status**: `<Passed / Link to test results>`
- **Platforms Included**: `Android`, `iOS` *(+ `Web` if applicable)*

### Rollout & Risk Mitigation
- **XPC / Remote Config Kill Switch**: `<flag_key>` (default `false`; instant disable without app release)
- **Rollout Plan**: `Internal/Dogfood -> 5% -> 25% -> 50% -> 100%`
- **Monitoring & Alerts**:
  - Firebase Crashlytics crash-free users threshold: `>= 99.9%`
  - API error rate alert threshold: `<threshold>`
- **Rollback Procedure**: Flip `<flag_key>` to `false` in Remote Config/XPC console.

### Sign-Off Checklist
- [ ] Tech Doc approved
- [ ] Android & iOS parity verified
- [ ] Dev Test completed
- [ ] Crashlytics & analytics events verified

---

## 3. Slack Stakeholder Notification Template (Gate 7)
Post this to the designated release/stakeholder Slack channel once both builds & artifacts are generated:

```text
🚀 *New Builds Available: <Feature Name> (<JIRA-KEY>)*

*Platforms & Artifacts:*
• *Android*: `<artifact_name.apk / .aab>` — `<artifact_link_or_path>` (Branch: `<branch>`)
• *iOS*: `<artifact_name.ipa / .xcarchive>` — `<artifact_link_or_path>` (Branch: `<branch>`)
• *Web (if applicable)*: `<bundle_path_or_url>`

*Feature & Governance:*
• *Tech Doc*: <link>
• *Dev Test*: <status / link>
• *Launch Review*: <link>
• *XPC / Remote Config Flag(s)*: `<flag_key>` (default: `false`)

*QA / Stakeholders:* Please validate against the Dev Test checklist and reply in thread with any feedback.
```
