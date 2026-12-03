#!/usr/bin/env python3
"""Build a no-GitHub classroom pack (zip) teachers can put on Drive / USB / LMS.

Usage:
  python pack_for_classroom.py
  python pack_for_classroom.py --out dist/creature-sanctuary-quest-classroom.zip
"""
from __future__ import annotations

import argparse
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", ".venv", "venv", "dist"}
SKIP_SUFFIXES = {".db", ".pyc", ".zip"}
SKIP_NAMES = {"pack_for_classroom.py"}  # keep script in repo; optional inside zip


def should_skip(path: Path) -> bool:
    rel = path.relative_to(ROOT)
    if set(rel.parts) & SKIP_DIRS:
        return True
    if path.suffix in SKIP_SUFFIXES:
        return True
    if path.name in SKIP_NAMES:
        return True
    return False


def build_zip(out: Path) -> int:
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        out.unlink()
    count = 0
    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(ROOT.rglob("*")):
            if not path.is_file() or should_skip(path):
                continue
            arc = Path("creature-sanctuary-quest") / path.relative_to(ROOT)
            zf.write(path, arc.as_posix())
            count += 1
        # Always include a short start-here note at the zip root
        readme = """Creature Sanctuary Quest — Classroom Pack (No GitHub needed)

1) Unzip this folder anywhere (USB, Downloads, shared Drive).
2) Install Python 3.12+ from https://www.python.org/downloads/
   (ChromeOS: enable Linux / use a school Windows lab / ask teacher)
3) Open a terminal in the unzipped creature-sanctuary-quest folder:

     python -m pip install -r requirements.txt
     python bootstrap.py --skip-install
     pytest stage_0_invent_your_world/test_stage_0.py -s

4) Read NO_GITHUB.md and CREATIVE_PATH.md

GitHub / Codespaces are OPTIONAL mirrors — not required.
"""
        zf.writestr("START_HERE.txt", readme)
    return count


def main() -> int:
    parser = argparse.ArgumentParser(description="Pack curriculum zip for offline / LMS use")
    parser.add_argument(
        "--out",
        type=Path,
        default=ROOT / "dist" / "creature-sanctuary-quest-classroom.zip",
    )
    args = parser.parse_args()
    n = build_zip(args.out.resolve())
    print(f"Packed {n} files -> {args.out.resolve()}")
    print("Share that zip via Google Drive, USB, Canvas, Schoology, email, etc.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
