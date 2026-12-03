"""Progress for the one-page Scratch-style adventure."""
from __future__ import annotations

import json
from pathlib import Path

PROGRESS_FILE = Path(__file__).resolve().parent / "progress.json"

# Ordered building-block steps (one screen at a time)
STEP_ORDER = [
    "welcome",
    "world",
    "play",
    "blocks_var",
    "blocks_bag",
    "blocks_if",
    "blocks_build",
    "blocks_python",
    "code_lab",
    "terminal",
    "graduate",
]

DEFAULT = {
    "step": "welcome",
    "completed": [],
    "world_saved": False,
    "playground_done": False,
    "blocks_var": False,
    "blocks_bag": False,
    "blocks_if": False,
    "blocks_build": False,
    "blocks_python": False,
    "code_lab_passed": False,
    "terminal": {
        "meet_terminal": False,
        "python_version": False,
        "pip_install": False,
        "run_stage1": False,
        "run_pytest": False,
    },
    # Folder stages 2–6 (pytest-verified)
    "stages": {
        "stage2": False,
        "stage3": False,
        "stage4": False,
        "stage5": False,
        "stage6": False,
    },
}


def load_progress() -> dict:
    if PROGRESS_FILE.exists():
        data = json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))
        merged = json.loads(json.dumps(DEFAULT))
        for k, v in data.items():
            if k == "terminal" and isinstance(v, dict):
                merged["terminal"].update(v)
            elif k == "stages" and isinstance(v, dict):
                merged["stages"].update(v)
            elif k == "completed" and isinstance(v, list):
                merged["completed"] = v
            else:
                merged[k] = v
        # Migrate old hub flags
        if data.get("world_saved") and "world" not in merged["completed"]:
            merged["completed"].append("world")
        if data.get("playground_done") and "play" not in merged["completed"]:
            merged["completed"].append("play")
        if data.get("code_lab_passed") and "code_lab" not in merged["completed"]:
            merged["completed"].append("code_lab")
        return merged
    return json.loads(json.dumps(DEFAULT))


def save_progress(data: dict) -> None:
    PROGRESS_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")


def mark(key: str, value: bool = True) -> dict:
    data = load_progress()
    if key.startswith("terminal."):
        data["terminal"][key.split(".", 1)[1]] = value
    elif key.startswith("stages."):
        data.setdefault("stages", {})[key.split(".", 1)[1]] = value
    else:
        data[key] = value
    save_progress(data)
    return data


def complete_step(step_id: str) -> dict:
    data = load_progress()
    if step_id not in data["completed"]:
        data["completed"].append(step_id)
    # flag mirrors for older code
    flags = {
        "world": "world_saved",
        "play": "playground_done",
        "blocks_var": "blocks_var",
        "blocks_bag": "blocks_bag",
        "blocks_if": "blocks_if",
        "blocks_build": "blocks_build",
        "blocks_python": "blocks_python",
        "code_lab": "code_lab_passed",
    }
    if step_id in flags:
        data[flags[step_id]] = True
    # advance pointer
    if step_id in STEP_ORDER:
        i = STEP_ORDER.index(step_id)
        if i + 1 < len(STEP_ORDER):
            data["step"] = STEP_ORDER[i + 1]
        else:
            data["step"] = "graduate"
    save_progress(data)
    return data


def goto_step(step_id: str) -> dict:
    data = load_progress()
    if step_id in STEP_ORDER:
        # only allow going to completed steps or the current frontier
        frontier = data.get("step", "welcome")
        fi = STEP_ORDER.index(frontier) if frontier in STEP_ORDER else 0
        si = STEP_ORDER.index(step_id)
        if si <= fi or step_id in data.get("completed", []):
            data["step"] = step_id
            save_progress(data)
    return data


def terminal_level(data: dict | None = None) -> int:
    data = data or load_progress()
    order = ["meet_terminal", "python_version", "pip_install", "run_stage1", "run_pytest"]
    level = 0
    for step in order:
        if data["terminal"].get(step):
            level += 1
        else:
            break
    return level


def step_index(step_id: str | None = None) -> int:
    data = load_progress()
    sid = step_id or data.get("step", "welcome")
    if sid not in STEP_ORDER:
        return 0
    return STEP_ORDER.index(sid)
