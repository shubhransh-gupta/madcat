#!/usr/bin/env python3
"""Visual Figma-to-Simulator/Emulator PNG comparison helper (zero external deps)."""

from __future__ import annotations

import argparse
import json
import struct
import zlib
from pathlib import Path
from typing import Any


def _read_png(path: Path) -> tuple[int, int, bytes]:
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"Not a valid PNG file: {path}")
    pos = 8
    width = height = 0
    idat_chunks: list[bytes] = []
    while pos < len(data):
        length = struct.unpack(">I", data[pos : pos + 4])[0]
        chunk_type = data[pos + 4 : pos + 8]
        chunk_data = data[pos + 8 : pos + 8 + length]
        pos += 12 + length
        if chunk_type == b"IHDR":
            width, height = struct.unpack(">II", chunk_data[:8])
        elif chunk_type == b"IDAT":
            idat_chunks.append(chunk_data)
        elif chunk_type == b"IEND":
            break
    raw = zlib.decompress(b"".join(idat_chunks))
    return width, height, raw


def compare_pngs(figma_path: Path, actual_path: Path, tolerance_pct: float = 2.0) -> dict[str, Any]:
    fw, fh, fraw = _read_png(figma_path)
    aw, ah, araw = _read_png(actual_path)

    if (fw, fh) != (aw, ah):
        return {
            "match": False,
            "reason": "dimension_mismatch",
            "figmaDimensions": [fw, fh],
            "actualDimensions": [aw, ah],
            "diffPercent": 100.0,
        }

    total = max(len(fraw), 1)
    diff_bytes = sum(1 for a, b in zip(fraw, araw) if abs(a - b) > 4)
    diff_pct = round((diff_bytes / total) * 100.0, 3)
    return {
        "match": diff_pct <= tolerance_pct,
        "figmaDimensions": [fw, fh],
        "actualDimensions": [aw, ah],
        "diffPercent": diff_pct,
        "tolerancePercent": tolerance_pct,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare Figma reference PNG against simulator/emulator screenshot")
    parser.add_argument("--figma", type=Path, required=True)
    parser.add_argument("--actual", type=Path, required=True)
    parser.add_argument("--tolerance", type=float, default=2.0)
    args = parser.parse_args()

    print(json.dumps(compare_pngs(args.figma, args.actual, args.tolerance), indent=2))


if __name__ == "__main__":
    main()
