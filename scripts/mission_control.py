#!/usr/bin/env python3
"""Local-first HTTP server for MadCat Mission Control IDE."""

from __future__ import annotations

import argparse
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
DASHBOARD_HTML = ROOT_DIR / "dashboard" / "index.html"


def build_status_payload(workspace: Path) -> dict[str, Any]:
    spec_file = workspace / "madcat.spec.json"
    spec = json.loads(spec_file.read_text(encoding="utf-8")) if spec_file.exists() else None

    contracts: dict[str, str] = {}
    gen_dir = workspace / "generated"
    if gen_dir.exists():
        for plat, ext in (("android", "*.kt"), ("ios", "*.swift"), ("web", "*.ts")):
            plat_dir = gen_dir / plat
            if plat_dir.exists():
                matches = sorted(plat_dir.glob(ext))
                if matches:
                    contracts[plat] = matches[0].read_text(encoding="utf-8")

    return {"workspace": str(workspace), "spec": spec, "contracts": contracts}


def make_handler(workspace: Path) -> type[BaseHTTPRequestHandler]:
    class MadCatHandler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            if self.path == "/api/status":
                body = json.dumps(build_status_payload(workspace)).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return

            html = DASHBOARD_HTML.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html)))
            self.end_headers()
            self.wfile.write(html)

        def log_message(self, format: str, *args: Any) -> None:
            return

    return MadCatHandler


def main() -> None:
    parser = argparse.ArgumentParser(description="Launch MadCat Mission Control IDE")
    parser.add_argument("--workspace", type=Path, default=Path.cwd())
    parser.add_argument("--port", type=int, default=4242)
    args = parser.parse_args()

    server = HTTPServer(("127.0.0.1", args.port), make_handler(args.workspace))
    print(f"MadCat Mission Control running at http://127.0.0.1:{args.port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()


if __name__ == "__main__":
    main()
