#!/usr/bin/env python3
"""Cross-Platform Parity Judge: verifies Android, iOS & Web codebases against madcat.spec.json."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def _collect_source_text(root: Path, extensions: tuple[str, ...]) -> str:
    if not root.exists():
        return ""
    chunks: list[str] = []
    for ext in extensions:
        for path in root.rglob(f"*{ext}"):
            if any(part in (".git", "node_modules", "build", ".build", "DerivedData") for part in path.parts):
                continue
            try:
                chunks.append(path.read_text(encoding="utf-8", errors="ignore"))
            except OSError:
                continue
    return "\n".join(chunks)


def audit_parity(
    spec_path: Path,
    android_dir: Path | None = None,
    ios_dir: Path | None = None,
    web_dir: Path | None = None,
) -> dict[str, Any]:
    spec = json.loads(spec_path.read_text(encoding="utf-8"))

    expected_tokens: list[tuple[str, str]] = []
    for flag in spec.get("flags", []):
        expected_tokens.append(("flag", flag["key"]))
    for ep in spec.get("endpoints", []):
        expected_tokens.append(("endpoint", ep["path"]))
    for state in spec.get("states", []):
        expected_tokens.append(("state", state))
    for model in spec.get("models", []):
        expected_tokens.append(("model", model["name"]))
        for field in model.get("fields", []):
            expected_tokens.append(("field", field["name"]))

    platforms: dict[str, tuple[Path | None, tuple[str, ...]]] = {
        "android": (android_dir, (".kt", ".java")),
        "ios": (ios_dir, (".swift",)),
        "web": (web_dir, (".ts", ".tsx", ".js")),
    }

    report: dict[str, Any] = {"feature": spec.get("feature", ""), "platforms": {}, "drift": []}
    scores: list[float] = []

    for name, (directory, exts) in platforms.items():
        if directory is None:
            continue
        corpus = _collect_source_text(directory, exts).lower()
        found: list[str] = []
        missing: list[str] = []
        for kind, token in expected_tokens:
            if token.lower() in corpus:
                found.append(f"{kind}:{token}")
            else:
                missing.append(f"{kind}:{token}")

        total = max(len(expected_tokens), 1)
        score = round((len(found) / total) * 100.0, 1)
        scores.append(score)
        report["platforms"][name] = {
            "scorePercent": score,
            "matched": len(found),
            "total": len(expected_tokens),
            "missing": missing,
        }
        for item in missing:
            report["drift"].append({"platform": name, "missing": item})

    report["overallParityScore"] = round(sum(scores) / len(scores), 1) if scores else 0.0
    report["parityPassed"] = report["overallParityScore"] == 100.0 and len(scores) > 0
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit 1:1 parity across Android, iOS, and Web codebases")
    parser.add_argument("--spec", type=Path, required=True)
    parser.add_argument("--android", type=Path)
    parser.add_argument("--ios", type=Path)
    parser.add_argument("--web", type=Path)
    args = parser.parse_args()

    result = audit_parity(args.spec, args.android, args.ios, args.web)
    print(json.dumps(result, indent=2))
    if not result["parityPassed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
