#!/usr/bin/env python3
"""Self-Healing Autonomous Test Classifier for XCUITest, Android UI/Unit, and Web E2E."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

PATTERNS = [
    (
        "ui_selector_drift",
        re.compile(r"No matches found for|Unable to find|NoSuchElement|locator\.|waiting for selector", re.I),
        "UI selector/accessibility ID drifted after Figma update. Update test identifier & rerun.",
    ),
    (
        "api_contract_mismatch",
        re.compile(r"DecodingError|JsonDecoding|404|500|Unexpected status code|SerializationException", re.I),
        "API payload or status mismatch. Verify madcat.spec.json contract & mock fixtures across all platforms.",
    ),
    (
        "null_or_crash_regression",
        re.compile(r"NullPointerException|EXC_BAD_ACCESS|fatalError|IndexOutOfBounds|AssertionError", re.I),
        "Logic/nullability regression detected. Fix root cause in centralized business logic & check sibling platforms.",
    ),
    (
        "flaky_timing",
        re.compile(r"timed out|TimeoutException|waitForExistence.*false", re.I),
        "Async timing flakiness. Replace fixed sleeps with explicit state/idle waits & rerun.",
    ),
]


def classify_test_failure(log_text: str) -> dict[str, Any]:
    findings: list[dict[str, str]] = []
    for category, pattern, action in PATTERNS:
        match = pattern.search(log_text)
        if match:
            findings.append(
                {
                    "category": category,
                    "matchedSignal": match.group(0),
                    "recommendedAction": action,
                }
            )

    if not findings:
        findings.append(
            {
                "category": "unknown_failure",
                "matchedSignal": "",
                "recommendedAction": "Inspect full test log, fix root cause, and rerun all unit + UI test suites.",
            }
        )

    return {
        "autoHealable": any(f["category"] in ("ui_selector_drift", "flaky_timing") for f in findings),
        "mustBlockGate4": True,
        "findings": findings,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Classify test failure log for MadCat self-healing test loop")
    parser.add_argument("--log", type=Path, required=True, help="Path to failing test log file")
    args = parser.parse_args()

    text = args.log.read_text(encoding="utf-8", errors="ignore")
    print(json.dumps(classify_test_failure(text), indent=2))


if __name__ == "__main__":
    main()
