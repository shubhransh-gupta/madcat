#!/usr/bin/env python3
"""Initialize MadCat IDE, agent rules, and spec scaffolding in any repository."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

AGENT_INSTRUCTIONS = """# MadCat Cross-Platform Engineering Rules

This repository is managed with **MadCat** for 1:1 Android, iOS, and optional Web parity.

1. **PR-First Git Workflow:** Never commit or push directly to `main`/`master`. Always create a `feat/` or `fix/` branch and open a Pull Request.
2. **Centralized Business Logic:** Mirror state machines, API contracts, and XPC/Remote Config flags identically across Android, iOS, and Web (`madcat.spec.json`).
3. **Hard Dev Test Gate:** Automated Unit Tests + UI Tests (`XCUITest` on iOS, Compose/Espresso UI Tests on Android, Playwright/E2E on Web) must all be written, rerun, and passing before Launch Review, Builds, or Slack notifications.
"""

DEFAULT_SPEC = {
    "feature": "SampleFeature",
    "jira": "PROJ-101",
    "androidPackage": "com.company.app.feature",
    "flags": [
        {"key": "enable_sample_feature", "type": "bool", "default": False}
    ],
    "models": [
        {
            "name": "SamplePayload",
            "fields": [
                {"name": "id", "type": "string"},
                {"name": "title", "type": "string"},
                {"name": "isActive", "type": "bool"},
            ],
        }
    ],
    "states": ["Idle", "Loading", "Success", "Error"],
    "endpoints": [
        {"name": "fetchSample", "method": "GET", "path": "/v1/sample"}
    ],
}


def init_workspace(
    root: Path,
    android_repo: str = "",
    ios_repo: str = "",
    web_repo: str = "",
    force: bool = False,
) -> list[str]:
    root.mkdir(parents=True, exist_ok=True)
    created: list[str] = []

    config_path = root / ".madcat" / "config.json"
    config_path.parent.mkdir(parents=True, exist_ok=True)
    if force or not config_path.exists():
        config = {
            "version": 1,
            "repos": {
                "android": android_repo or str(root),
                "ios": ios_repo or str(root),
                "web": web_repo,
            },
            "prFirst": True,
            "hardTestGate": True,
        }
        config_path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
        created.append(str(config_path))

    spec_path = root / "madcat.spec.json"
    if force or not spec_path.exists():
        spec_path.write_text(json.dumps(DEFAULT_SPEC, indent=2) + "\n", encoding="utf-8")
        created.append(str(spec_path))

    for filename in ("AGENTS.md", "CLAUDE.md", ".cursorrules"):
        target = root / filename
        if force or not target.exists():
            target.write_text(AGENT_INSTRUCTIONS, encoding="utf-8")
            created.append(str(target))

    return created


def main() -> None:
    parser = argparse.ArgumentParser(description="Initialize MadCat in a workspace")
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--android", default="")
    parser.add_argument("--ios", default="")
    parser.add_argument("--web", default="")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    files = init_workspace(args.root, args.android, args.ios, args.web, force=args.force)
    print(json.dumps({"initialized": files}, indent=2))


if __name__ == "__main__":
    main()
