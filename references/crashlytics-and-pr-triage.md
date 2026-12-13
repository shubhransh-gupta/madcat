# Firebase Crashlytics & Existing PR Triage Playbook

Use this playbook in **Workflow B** when analyzing production crashes or bug cases.

---

## 1. Existing PR Context
1. Search recent/related PRs in **both** Android and iOS (and Web, if applicable) repos for the affected module or feature.
2. Note:
   - Previous bug fixes in the same flow
   - Recent changes to API payloads, XPC/Remote Config flags, or concurrency/threading
   - Any platform-specific workarounds that broke parity

## 2. Firebase Crashlytics Stack Trace Analysis
Extract and verify the following from the Crashlytics report:
1. **Exception & Fatal/Non-Fatal**: Exact exception class, message, and signal (`EXC_BAD_ACCESS`, `NullPointerException`, `IllegalStateException`, etc.).
2. **Crashing Frame**: Exact file, method, and line number in app code (ignore system/SDK frames above/below until the app boundary).
3. **Environment**: App version, OS version, device model, background vs. foreground state.
4. **Breadcrumbs & Custom Keys**: Last user actions, active XPC/Remote Config flag values, and last API call.

## 3. Root Cause & Cross-Platform Parity Check
- **Root Cause**: Explain *why* the state became invalid (e.g., null/missing API field, race condition, main-thread violation, unhandled flag default).
- **Sibling Platform Audit**: Search the *other* platform's codebase for the same business-logic condition. If the bug exists in the shared logic, fix **both** Android and iOS together.

## 4. Fix & Regression Verification
1. Apply the minimal, root-cause fix in the business logic (and guard at the boundary).
2. Add a unit test in **each** fixed codebase that reproduces the exact Crashlytics input/state and asserts no crash.
3. Run the test suite, verify existing PR conventions, and produce a concise RCA summary linking the Crashlytics issue, PRs, and test results.
