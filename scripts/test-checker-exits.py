#!/usr/bin/env python3
"""Verify the source checker's documented exit codes with local fixtures."""

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "plugins" / "dpdpa-india" / "skills" / "dpdpa-india" / "scripts" / "check-updates.py"


PDF = b"%PDF-1.7 test file\n"


class Pages(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        body = b"<h1>Access Denied</h1>" if self.path == "/denied" else PDF
        self.send_response(200)
        self.send_header("Content-Length", str(len(body) + (500 if self.path == "/short" else 0)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args: object) -> None:
        pass


def run_case(directory: Path, name: str, url: str, digest: str, expected: int, kind: str = "text", lock_text: str | None = None) -> None:
    case = directory / name
    case.mkdir()
    shutil.copy2(CHECKER, case / "check-updates.py")
    lock = {
        "verified": "2026-08-15",
        "sources": [
            {
                "id": name,
                "label": name,
                "url": url,
                "type": kind,
                "sha256": digest,
                "feeds": "test fixture",
            }
        ],
    }
    (case / "sources.lock.json").write_text(lock_text or json.dumps(lock), encoding="utf-8")
    commands = {"python": [sys.executable, str(case / "check-updates.py"), "--json"]}
    powershell = shutil.which("powershell") or shutil.which("pwsh")
    if powershell and url.startswith("http"):
        shutil.copy2(CHECKER.with_suffix(".ps1"), case / "check-updates.ps1")
        commands["powershell"] = [powershell, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(case / "check-updates.ps1"), "-Json"]
    for shell, command in commands.items():
        result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
        if result.returncode != expected or "Traceback" in result.stderr:
            raise AssertionError(
                f"{name} ({shell}): expected exit {expected}, got {result.returncode}\n{result.stdout}\n{result.stderr}"
            )
        print(f"PASS {name} exit {expected} ({shell})")


def main() -> int:
    with tempfile.TemporaryDirectory(prefix="dpdpa-checker-") as temp:
        directory = Path(temp)
        body = directory / "source.txt"
        body.write_bytes(b"known source\n")
        digest = hashlib.sha256(body.read_bytes()).hexdigest()
        run_case(directory, "current", body.as_uri(), digest, 0)
        run_case(directory, "changed", body.as_uri(), "0" * 64, 1)
        run_case(directory, "incomplete", (directory / "missing.txt").as_uri(), digest, 2)
        server = ThreadingHTTPServer(("127.0.0.1", 0), Pages)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{server.server_port}"
        good = hashlib.sha256(PDF).hexdigest()
        run_case(directory, "pdf-current", f"{base}/good", good, 0, "pdf")
        run_case(directory, "pdf-changed", f"{base}/good", "0" * 64, 1, "pdf")
        run_case(directory, "error-page", f"{base}/denied", good, 2, "pdf")
        run_case(directory, "cut-short", f"{base}/short", good, 2, "pdf")
        run_case(directory, "bad-lock", f"{base}/good", good, 2, "pdf", "{ not json")
        server.shutdown()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
