#!/usr/bin/env python3
"""Cross-Platform Blast-Radius & Kill-Switch Analyzer for Crashlytics & PRs."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


def analyze_blast_radius(spec_path: Path, trace_or_diff: str) -> dict[str, Any]:
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    lower_input = trace_or_diff.lower()

    primary_platform = "cross-platform"
    if re.search(r"nullpointerexception|kotlin|java\.|\.kt\b", trace_or_diff, re.I):
        primary_platform = "android"
    elif re.search(r"exc_bad_access|swift|uikit|xcuitest|\.swift\b", trace_or_diff, re.I):
        primary_platform = "ios"
    elif re.search(r"typeerror|react|playwright|\.tsx?\b", trace_or_diff, re.I):
        primary_platform = "web"

    matched_endpoints = [
        ep["path"] for ep in spec.get("endpoints", []) if ep["path"].lower() in lower_input or ep["name"].lower() in lower_input
    ]
    matched_models = [
        m["name"] for m in spec.get("models", []) if m["name"].lower() in lower_input
    ]
    kill_switches = [flag["key"] for flag in spec.get("flags", [])]

    return {
        "feature": spec.get("feature", ""),
        "jira": spec.get("jira", ""),
        "primaryPlatform": primary_platform,
        "auditSiblingPlatforms": [p for p in ("android", "ios", "web") if p != primary_platform],
        "matchedEndpoints": matched_endpoints,
        "matchedModels": matched_models,
        "availableKillSwitches": kill_switches,
        "requiredActions": [
            "Check sibling platforms for the same business-logic condition.",
            "Add regression Unit + UI/XCUITest reproducing this scenario.",
            "If production severity is high, flip kill-switch flag(s) to false immediately.",
            "Open fix/ PR (never push directly to main).",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze cross-platform blast radius from Crashlytics trace or diff")
    parser.add_argument("--spec", type=Path, required=True)
    parser.add_argument("--input", type=Path, required=True, help="File containing stack trace or git diff")
    args = parser.parse_args()

    text = args.input.read_text(encoding="utf-8", errors="ignore")
    print(json.dumps(analyze_blast_radius(args.spec, text), indent=2))


if __name__ == "__main__":
    main()
