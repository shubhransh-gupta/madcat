#!/usr/bin/env python3
"""Automated unit & integration tests for MadCat CLI, codegen, init, visual diff, and Mission Control."""

from __future__ import annotations

import json
import struct
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import blast_radius  # noqa: E402
import madcat_init  # noqa: E402
import mission_control  # noqa: E402
import parity_audit  # noqa: E402
import self_heal  # noqa: E402
import spec_codegen  # noqa: E402
import visual_diff  # noqa: E402


def _make_solid_png(path: Path, width: int, height: int, rgb: tuple[int, int, int]) -> None:
    def chunk(tag: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    row = b"\x00" + bytes(rgb) * width
    raw = row * height
    idat = zlib.compress(raw)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b"")
    path.write_bytes(png)


class MadCatTests(unittest.TestCase):
    def test_spec_codegen_generates_parity_contracts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "generated"
            outputs = spec_codegen.generate_all(ROOT / "examples" / "madcat.spec.json", out_dir, include_web=True)

            self.assertIn("android", outputs)
            self.assertIn("ios", outputs)
            self.assertIn("web", outputs)
            self.assertIn("fixtures", outputs)

            kt = Path(outputs["android"]).read_text(encoding="utf-8")
            sw = Path(outputs["ios"]).read_text(encoding="utf-8")
            ts = Path(outputs["web"]).read_text(encoding="utf-8")
            fixtures = json.loads(Path(outputs["fixtures"]).read_text(encoding="utf-8"))

            self.assertIn("object InstantCheckoutFlags", kt)
            self.assertIn("data class CheckoutSession", kt)
            self.assertIn("public enum InstantCheckoutFlags", sw)
            self.assertIn("public struct CheckoutSession: Codable", sw)
            self.assertIn("export const InstantCheckoutFlags", ts)
            self.assertIn("export interface CheckoutSession", ts)
            self.assertEqual(fixtures["endpointCount"], 2)
            self.assertEqual(len(fixtures["flagScenarios"]), 2)

    def test_madcat_init_creates_ide_and_agent_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp) / "repo"
            created = madcat_init.init_workspace(ws, android_repo="/a", ios_repo="/i")
            self.assertTrue((ws / ".madcat" / "config.json").exists())
            self.assertTrue((ws / "madcat.spec.json").exists())
            self.assertTrue((ws / "AGENTS.md").exists())
            self.assertTrue((ws / "CLAUDE.md").exists())
            self.assertTrue((ws / ".cursorrules").exists())
            self.assertEqual(len(created), 5)

    def test_visual_diff_detects_match_and_mismatch(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p1 = Path(tmp) / "figma.png"
            p2 = Path(tmp) / "same.png"
            p3 = Path(tmp) / "diff.png"
            _make_solid_png(p1, 4, 4, (10, 20, 30))
            _make_solid_png(p2, 4, 4, (10, 20, 30))
            _make_solid_png(p3, 4, 4, (250, 250, 250))

            res_same = visual_diff.compare_pngs(p1, p2)
            self.assertTrue(res_same["match"])
            self.assertEqual(res_same["diffPercent"], 0.0)

            res_diff = visual_diff.compare_pngs(p1, p3)
            self.assertFalse(res_diff["match"])
            self.assertGreater(res_diff["diffPercent"], 50.0)

    def test_mission_control_status_payload_reads_spec_and_contracts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            spec_src = ROOT / "examples" / "madcat.spec.json"
            (ws / "madcat.spec.json").write_text(spec_src.read_text(encoding="utf-8"), encoding="utf-8")
            spec_codegen.generate_all(ws / "madcat.spec.json", ws / "generated", include_web=True)

            payload = mission_control.build_status_payload(ws)
            self.assertEqual(payload["spec"]["feature"], "InstantCheckout")
            self.assertIn("android", payload["contracts"])
            self.assertIn("ios", payload["contracts"])
            self.assertIn("web", payload["contracts"])

    def test_parity_audit_scores_generated_repos_100_percent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            gen_dir = Path(tmp) / "generated"
            spec_path = ROOT / "examples" / "madcat.spec.json"
            spec_codegen.generate_all(spec_path, gen_dir, include_web=True)

            report = parity_audit.audit_parity(
                spec_path,
                android_dir=gen_dir / "android",
                ios_dir=gen_dir / "ios",
                web_dir=gen_dir / "web",
            )
            self.assertTrue(report["parityPassed"])
            self.assertEqual(report["overallParityScore"], 100.0)

    def test_self_heal_classifies_xcuitest_selector_drift(self) -> None:
        log = "XCUITest failed: No matches found for descendants matching identifier 'checkout_btn'"
        res = self_heal.classify_test_failure(log)
        self.assertTrue(res["autoHealable"])
        self.assertEqual(res["findings"][0]["category"], "ui_selector_drift")

    def test_blast_radius_maps_crash_to_sibling_platforms_and_kill_switches(self) -> None:
        trace = "Fatal Exception: java.lang.NullPointerException at CheckoutSession /v1/checkout/init"
        res = blast_radius.analyze_blast_radius(ROOT / "examples" / "madcat.spec.json", trace)
        self.assertEqual(res["primaryPlatform"], "android")
        self.assertIn("ios", res["auditSiblingPlatforms"])
        self.assertIn("enable_instant_checkout", res["availableKillSwitches"])
        self.assertIn("/v1/checkout/init", res["matchedEndpoints"])


if __name__ == "__main__":
    unittest.main()
