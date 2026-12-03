"""Generate bootstrap.py with an embedded zip of this curriculum."""
from __future__ import annotations

import base64
import io
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parent
skip_parts = {".git", "__pycache__", ".pytest_cache", ".venv", "venv"}
skip_suffixes = {".db", ".pyc"}
skip_names = {"bootstrap.py", "_make_bootstrap.py"}

buf = io.BytesIO()
count = 0
with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel_parts = path.relative_to(root).parts
        if set(rel_parts) & skip_parts:
            continue
        if path.suffix in skip_suffixes or path.name in skip_names:
            continue
        rel = path.relative_to(root).as_posix()
        zf.write(path, rel)
        count += 1

payload = base64.b64encode(buf.getvalue()).decode("ascii")
chunks = [payload[i : i + 120] for i in range(0, len(payload), 120)]
blob = "\n".join(f'    "{c}"' for c in chunks)

script = f'''#!/usr/bin/env python3
"""Creature Sanctuary Quest — one-command bootstrap.

Usage:
  python bootstrap.py                  # install deps + print quest map (in this repo)
  python bootstrap.py --out PATH       # recreate the full project tree at PATH
  python bootstrap.py --out PATH --skip-install
"""
from __future__ import annotations

import argparse
import base64
import io
import subprocess
import sys
import zipfile
from pathlib import Path

ARCHIVE_B64 = (
{blob}
)


def extract_to(target: Path) -> int:
    target.mkdir(parents=True, exist_ok=True)
    raw = base64.b64decode("".join(ARCHIVE_B64))
    count = 0
    with zipfile.ZipFile(io.BytesIO(raw)) as zf:
        for info in zf.infolist():
            if info.is_dir():
                continue
            dest = target / info.filename
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(zf.read(info))
            count += 1
    return count


def install_deps(project: Path) -> None:
    req = project / "requirements.txt"
    if not req.exists():
        print("No requirements.txt found — skip pip install.")
        return
    print("Installing requirements...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", str(req)])


def print_map() -> None:
    print(
        """
Creature Sanctuary Quest is ready!

  Stage 1: python stage_1_terminal_pet/starter.py
  Stage 2: python stage_2_creature_oop/starter.py
  Stage 3: python stage_3_web_portal/starter.py
  Stage 4: python stage_4_multiplayer_db/starter.py
  Stage 5: python stage_5_live_fullstack/starter.py
  Stage 6: python stage_6_ai_creature_chat/starter.py

  Check a stage:  pytest stage_1_terminal_pet/test_stage_1.py -s
  Open MISSION.md in each stage folder for kid-friendly quests.
"""
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Bootstrap Creature Sanctuary Quest")
    parser.add_argument("--out", type=Path, help="Extract a fresh copy of the full curriculum here")
    parser.add_argument("--skip-install", action="store_true", help="Do not pip install requirements")
    args = parser.parse_args()

    if args.out:
        n = extract_to(args.out.resolve())
        print(f"Wrote {{n}} files to {{args.out.resolve()}}")
        project = args.out.resolve()
    else:
        project = Path(__file__).resolve().parent
        print(f"Using existing project at {{project}}")

    if not args.skip_install:
        try:
            install_deps(project)
        except subprocess.CalledProcessError as exc:
            print(f"pip install failed ({{exc}}). Continue anyway.")

    print_map()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
'''

out = root / "bootstrap.py"
out.write_text(script, encoding="utf-8")
print(f"bootstrap.py written ({count} files packed, {out.stat().st_size} bytes)")
