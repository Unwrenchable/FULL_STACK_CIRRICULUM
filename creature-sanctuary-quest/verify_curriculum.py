#!/usr/bin/env python3
"""Teacher / CI check: every stage solution must keep its pytest green."""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

CHECKS: list[tuple[str, list[tuple[str, str]]]] = [
    ("stage_0", []),  # no solution swap — world passport only
    (
        "stage_1_terminal_pet",
        [("stage_1_terminal_pet/starter.py", "stage_1_terminal_pet/solution/main.py")],
    ),
    (
        "stage_2_creature_oop",
        [("stage_2_creature_oop/starter.py", "stage_2_creature_oop/solution/main.py")],
    ),
    (
        "stage_3_web_portal",
        [("stage_3_web_portal/starter.py", "stage_3_web_portal/solution/app.py")],
    ),
    (
        "stage_4_multiplayer_db",
        [("stage_4_multiplayer_db/starter.py", "stage_4_multiplayer_db/solution/app.py")],
    ),
    (
        "stage_5_live_fullstack",
        [("stage_5_live_fullstack/starter.py", "stage_5_live_fullstack/solution/app.py")],
    ),
    (
        "stage_6_ai_creature_chat",
        [
            ("stage_6_ai_creature_chat/starter.py", "stage_6_ai_creature_chat/solution/app.py"),
            (
                "stage_6_ai_creature_chat/templates/talk_dashboard.html",
                "stage_6_ai_creature_chat/solution/templates/talk_dashboard.html",
            ),
        ],
    ),
]


def run_pytest(target: Path) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", str(target), "-q", "--tb=line"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    return proc.returncode, (proc.stdout or "") + (proc.stderr or "")


def main() -> int:
    failures: list[str] = []

    # Stage 0 always against current tree
    code, out = run_pytest(ROOT / "stage_0_invent_your_world")
    print("stage_0:", "PASS" if code == 0 else "FAIL")
    if code != 0:
        failures.append("stage_0")
        print(out[-800:])

    for stage_dir, copies in CHECKS[1:]:
        backups: list[tuple[Path, bytes]] = []
        try:
            for dest_rel, src_rel in copies:
                dest = ROOT / dest_rel
                src = ROOT / src_rel
                backups.append((dest, dest.read_bytes()))
                shutil.copy2(src, dest)
            code, out = run_pytest(ROOT / stage_dir)
            print(f"{stage_dir}:", "PASS" if code == 0 else "FAIL")
            if code != 0:
                failures.append(stage_dir)
                print(out[-800:])
        finally:
            for dest, original in backups:
                dest.write_bytes(original)

    # Hub import smoke
    try:
        sys.path.insert(0, str(ROOT))
        from quest_hub.app import app  # noqa: F401
        from quest_hub.journey import FOLDER_TESTS, annotate_journey

        assert len(FOLDER_TESTS) == 5
        assert len(annotate_journey()) >= 9
        print("quest_hub: PASS")
    except Exception as exc:
        print("quest_hub: FAIL", exc)
        failures.append("quest_hub")

    if failures:
        print("\nFAILED:", ", ".join(failures))
        return 1
    print("\nAll curriculum solution checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
