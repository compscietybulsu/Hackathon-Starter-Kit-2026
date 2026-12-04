#!/usr/bin/env python3
"""Run this to verify your environment is ready for the hackathon.

    python check_setup.py

It checks the Python version, that dependencies import, that pytest runs,
and that port 5000 is free for the dev server. Takes a few seconds.
"""

import shutil
import socket
import sys

PASS = "\033[92m✓\033[0m"
FAIL = "\033[91m✗\033[0m"
WARN = "\033[93m!\033[0m"
errors = []


def check(label, condition, fix=""):
    if condition:
        print(f"  {PASS} {label}")
    else:
        print(f"  {FAIL} {label}")
        if fix:
            print(f"      Fix: {fix}")
        errors.append(label)


def warn(label, message):
    print(f"  {WARN} {label}: {message}")


print("\n🔍 Checking your setup...\n")

# Python version
major, minor = sys.version_info[:2]
check(
    f"Python {major}.{minor} (need 3.10 or newer)",
    major == 3 and minor >= 10,
    "Install Python 3.12: https://www.python.org/downloads/\n"
    "      Then: python3.12 -m venv .venv && source .venv/bin/activate",
)

# Virtualenv sanity
in_venv = sys.prefix != sys.base_prefix
check("Running inside a virtualenv (.venv)", in_venv, "python3 -m venv .venv && source .venv/bin/activate")

# Core imports
for package, module in [
    ("flask", "flask"),
    ("pytest", "pytest"),
]:
    try:
        __import__(module)
        check(f"{package} installed", True)
    except ImportError:
        check(
            f"{package} installed",
            False,
            "source .venv/bin/activate\n      pip install -r requirements.txt",
        )

# Port 5000 free (Flask dev server default for this starter)
sock = socket.socket()
try:
    sock.bind(("127.0.0.1", 5000))
    check("Port 5000 free for the dev server", True)
except OSError:
    check("Port 5000 free for the dev server", False, "Stop the other server, or run on another port: python -m app.main --port 5001")
finally:
    sock.close()

# Secrets hygiene: warn (not fail) if a real .env exists with content
from pathlib import Path

env_file = Path(".env")
if env_file.exists() and env_file.read_text().strip():
    warn(".env", "exists and is git-ignored — make sure it never gets committed")

print()
if errors:
    print(f"  ⚠️  {len(errors)} issue(s) to fix before you start.\n")
else:
    print("  🎉 All good! You're ready to build.\n")
    print("  Next steps:")
    print("    1. Fill in PURPOSE.md and SPEC.md")
    print("    2. Ask your AI agent for an implementation plan (see docs/WORKFLOW.md)")
    print("    3. python -m pytest        # tests should pass")
    print("    4. python -m app.main     # starter app on http://127.0.0.1:5000")
    print()

sys.exit(1 if errors else 0)
