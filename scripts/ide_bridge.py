#!/usr/bin/env python3
"""Direct Xcode & Android Studio IDE/Simulator/Emulator bridge for MadCat."""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path
from typing import Sequence


def _run(cmd: Sequence[str], cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, cwd=cwd, text=True, capture_output=True)


def xcode_list_simulators() -> list[dict[str, str]]:
    res = _run(["xcrun", "simctl", "list", "devices", "available", "--json"])
    if res.returncode != 0:
        raise RuntimeError(res.stderr.strip() or "xcrun simctl failed")
    data = json.loads(res.stdout)
    sims: list[dict[str, str]] = []
    for runtime, devices in data.get("devices", {}).items():
        for d in devices:
            sims.append(
                {
                    "runtime": runtime.split(".")[-1],
                    "name": d["name"],
                    "udid": d["udid"],
                    "state": d["state"],
                }
            )
    return sims


def xcode_boot_simulator(name_or_udid: str) -> str:
    res = _run(["xcrun", "simctl", "boot", name_or_udid])
    if res.returncode != 0 and "Unable to boot device in current state: Booted" not in res.stderr:
        raise RuntimeError(res.stderr.strip())
    return f"Simulator ready: {name_or_udid}"


def xcode_run_tests(
    repo: Path,
    scheme: str,
    destination: str,
    only_testing: str | None = None,
) -> subprocess.CompletedProcess[str]:
    cmd = [
        "xcodebuild",
        "test",
        "-scheme",
        scheme,
        "-destination",
        destination,
    ]
    if only_testing:
        cmd.extend(["-only-testing:" + only_testing])
    return _run(cmd, cwd=repo)


def xcode_screenshot(out_path: Path, udid: str = "booted") -> Path:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    res = _run(["xcrun", "simctl", "io", udid, "screenshot", str(out_path)])
    if res.returncode != 0:
        raise RuntimeError(res.stderr.strip() or "Failed to capture simulator screenshot")
    return out_path


def xcode_recent_crashes(limit: int = 10) -> list[str]:
    diag = Path.home() / "Library" / "Logs" / "DiagnosticReports"
    if not diag.exists():
        return []
    files = sorted(
        [p for p in diag.iterdir() if p.suffix in (".ips", ".crash")],
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    return [str(p) for p in files[:limit]]


def android_list_devices() -> list[str]:
    res = _run(["adb", "devices"])
    if res.returncode != 0:
        raise RuntimeError(res.stderr.strip() or "adb devices failed")
    lines = [ln.strip() for ln in res.stdout.splitlines()[1:] if ln.strip()]
    return lines


def android_run_tests(repo: Path, ui: bool = False) -> subprocess.CompletedProcess[str]:
    task = "connectedDebugAndroidTest" if ui else "testDebugUnitTest"
    gradlew = repo / "gradlew"
    cmd = [str(gradlew) if gradlew.exists() else "gradle", task]
    return _run(cmd, cwd=repo)


def android_screenshot(out_path: Path, serial: str | None = None) -> Path:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["adb"]
    if serial:
        cmd.extend(["-s", serial])
    cmd.extend(["exec-out", "screencap", "-p"])
    proc = subprocess.run(cmd, capture_output=True)
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.decode("utf-8", errors="replace"))
    out_path.write_bytes(proc.stdout)
    return out_path


def main() -> None:
    parser = argparse.ArgumentParser(description="MadCat Xcode & Android Studio IDE Bridge")
    sub = parser.add_subparsers(dest="platform", required=True)

    xc = sub.add_parser("xcode", help="Xcode & iOS Simulator commands")
    xc_sub = xc.add_subparsers(dest="action", required=True)
    xc_sub.add_parser("list-simulators")
    xc_boot = xc_sub.add_parser("boot")
    xc_boot.add_argument("target")
    xc_shot = xc_sub.add_parser("screenshot")
    xc_shot.add_argument("--out", type=Path, required=True)
    xc_shot.add_argument("--udid", default="booted")
    xc_sub.add_parser("crashes")
    xc_test = xc_sub.add_parser("test")
    xc_test.add_argument("--repo", type=Path, required=True)
    xc_test.add_argument("--scheme", required=True)
    xc_test.add_argument("--destination", default="platform=iOS Simulator,name=iPhone 16")
    xc_test.add_argument("--only-testing")

    an = sub.add_parser("android", help="Android Studio / Gradle / ADB commands")
    an_sub = an.add_subparsers(dest="action", required=True)
    an_sub.add_parser("list-devices")
    an_shot = an_sub.add_parser("screenshot")
    an_shot.add_argument("--out", type=Path, required=True)
    an_shot.add_argument("--serial")
    an_test = an_sub.add_parser("test")
    an_test.add_argument("--repo", type=Path, required=True)
    an_test.add_argument("--ui", action="store_true")

    args = parser.parse_args()
    if args.platform == "xcode":
        if args.action == "list-simulators":
            print(json.dumps(xcode_list_simulators(), indent=2))
        elif args.action == "boot":
            print(xcode_boot_simulator(args.target))
        elif args.action == "screenshot":
            print(xcode_screenshot(args.out, args.udid))
        elif args.action == "crashes":
            print(json.dumps(xcode_recent_crashes(), indent=2))
        elif args.action == "test":
            res = xcode_run_tests(args.repo, args.scheme, args.destination, args.only_testing)
            print(res.stdout)
            if res.stderr:
                print(res.stderr)
            raise SystemExit(res.returncode)
    elif args.platform == "android":
        if args.action == "list-devices":
            print(json.dumps(android_list_devices(), indent=2))
        elif args.action == "screenshot":
            print(android_screenshot(args.out, args.serial))
        elif args.action == "test":
            res = android_run_tests(args.repo, ui=args.ui)
            print(res.stdout)
            if res.stderr:
                print(res.stderr)
            raise SystemExit(res.returncode)


if __name__ == "__main__":
    main()
