#!/usr/bin/env python3
"""Run the searches in code-patterns.md on small samples. Needs ripgrep (rg)."""

from __future__ import annotations

import re
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "plugins" / "dpdpa-india" / "skills" / "dpdpa-india" / "references" / "code-patterns.md"

# comment above the search -> lines it must find, lines it must leave alone
CASES = {
    "PII fields": (
        ["emailAddress: string", "userEmail", "phone_number TEXT", "dateOfBirth", "aadhaarNumber", "panNumber",
         "full_name", "firstName", "bankAccount", "let dob = 1", "upiId"],
        ["const company = 1", "expand()", "platform", "flat list"]),
    "Inbound collection": (["await req.json()", "await request.json()", "request.form['a']", "req.body.email", "class A(BaseModel):"], []),
    "Pre-ticked": (
        ['<input type="checkbox" checked />', "checked={true}", 'checked="checked"', "defaultChecked",
         "marketing_ok BOOLEAN DEFAULT TRUE", "useState({ marketingOk: true })"],
        ['<input type="checkbox" />', "checked={value}"]),
    "Encryption in transit": (["sslmode=disable", "ssl: false", "http://api.example.com"], ["settled", "https://ok.example"]),
    "Secrets in code": (
        ["API_KEY=abcdefghijklmnop1234", 'apiKey: "sk_test_abcdefgh1234"', 'AWS_SECRET_ACCESS_KEY = "abcd1234efgh5678"',
         '"password": "longpassword99"', 'const token: string = "abcdefghijkl1234"',
         'jwtSecret: process.env.JWT_SECRET || "abc-def-ghi-2024"'],
        ["token = 1"]),
    "Third-party data egress": (["openai.chat.completions.create(", "anthropic.messages.create(", "Sentry.init(", "axios.post("], []),
    "Withdrawal path": (["withdrawConsent()", "unsubscribe"], []),
    "Logging that may leak": (
        ['console.error("failed", user.email)', "logger.info({ email }, 'x')", 'logger.error(f"bad {email}")',
         'logging.info("login %s", user.email)', 'log.info("user {}", email)', "console.log(userEmail)",
         "console.log(JSON.stringify(req.body))", "print(phone)"],
        ['console.log("started")']),
    "age": (["age: number", "dateOfBirth", "under_18", "parentPhone"], ["message", "page", "storage", "image"]),
    "Scheduled erasure": (["ttl: 60", "deleted_at", "DELETE FROM logs"], ["throttle"]),
}


def searches() -> list[tuple[str, list[str]]]:
    found, comment = [], ""
    for line in DOC.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            comment = line[2:]
        elif line.startswith("rg "):
            found.append((comment, shlex.split(line)))
    return found


def run(command: list[str], folder: Path) -> str:
    result = subprocess.run(command, cwd=folder, capture_output=True, text=True, encoding="utf-8", timeout=30, check=False)
    if result.returncode > 1:
        raise AssertionError(f"Search failed: {command}\n{result.stderr}")
    return result.stdout


def main() -> int:
    commands = searches()
    with tempfile.TemporaryDirectory(prefix="dpdpa-patterns-") as temp:
        folder = Path(temp)
        sample = folder / "sample.txt"
        for comment, command in commands:
            if command[-1] != ".":
                raise AssertionError(f"Search has no path and can wait for input: {comment}")
            sample.write_text("x\n", encoding="utf-8")
            run(command, folder)
        for key, (hits, misses) in CASES.items():
            command = next((c for text, c in commands if text.startswith("PII fields" if key == "PII fields" else key)), None)
            if key == "age":
                command = next(c for _, c in commands if "coppa" in " ".join(c))
            if command is None:
                raise AssertionError(f"No search found for: {key}")
            for text, wanted in [(t, True) for t in hits] + [(t, False) for t in misses]:
                sample.write_text(text + "\n", encoding="utf-8")
                if bool(run(command, folder)) is not wanted:
                    raise AssertionError(f"{key}: {'missed' if wanted else 'wrongly found'}: {text}")
            print(f"PASS {key}")
        sample.unlink()
        secret = "abcdefghijklmnop1234"
        (folder / ".env.example").write_text(f"API_KEY={secret}\n", encoding="utf-8")
        (folder / "app.py").write_text('password = "hunter2hunter2"\n', encoding="utf-8")
        everything = "".join(run(c, folder) for _, c in commands)
        if "hunter2" in everything or secret in everything:
            raise AssertionError("A search printed a secret value")
        print("PASS no search prints a secret assignment")
        output = run(next(c for text, c in commands if text.startswith("Secrets in code")), folder)
        if ".env.example" not in output or secret in output:
            raise AssertionError("Secret search must find dotfiles and hide the value")
        print("PASS secret in a dotfile found, value hidden")
        (folder / "db.js").write_text('x = "postgres://admin:pw12@host/db"\n', encoding="utf-8")
        url = next(c for _, c in commands if "://[" in " ".join(c))
        if "db.js" not in run(url, folder):
            raise AssertionError("Password in a database address was missed")
        print("PASS password in an address")
    print(f"PASS {len(commands)} searches run")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AssertionError as error:
        print(f"FAIL {error}", file=sys.stderr)
        raise SystemExit(1)
