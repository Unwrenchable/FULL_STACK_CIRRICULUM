#!/usr/bin/env python3
"""One command to begin: opens the browser Quest Hub.

Usage:
  python start_quest.py

Teachers can double-click start_quest.bat on Windows.
Students learn in the browser first; the Terminal Dojo teaches real commands later.
"""
from __future__ import annotations

import sys
import threading
import time
import webbrowser
from pathlib import Path

# Ensure repo root is importable when double-clicked / launched oddly
ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from quest_hub.app import app  # noqa: E402


def _open_browser() -> None:
    time.sleep(0.8)
    webbrowser.open("http://127.0.0.1:5000")


def main() -> None:
    print("=" * 56)
    print("  Creature Sanctuary Quest — Scratch-style Adventure")
    print("  Opened at http://127.0.0.1:5000")
    print("  One page · blocks first · then terminal.")
    print("  Press Ctrl+C to stop.")
    print("=" * 56)
    threading.Thread(target=_open_browser, daemon=True).start()
    app.run(host="0.0.0.0", port=5000, debug=False)


if __name__ == "__main__":
    main()
