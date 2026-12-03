"""Single source of truth for the learner journey (hub + docs)."""
from __future__ import annotations

from quest_hub.progress import load_progress, mark, terminal_level

# pytest paths relative to project root — used by hub Check Stage buttons
FOLDER_TESTS: dict[str, str] = {
    "stage2": "stage_2_creature_oop/test_stage_2.py",
    "stage3": "stage_3_web_portal/test_stage_3.py",
    "stage4": "stage_4_multiplayer_db/test_stage_4.py",
    "stage5": "stage_5_live_fullstack/test_stage_5.py",
    "stage6": "stage_6_ai_creature_chat/test_stage_6.py",
}

# One unified path. endpoint is a Flask endpoint name or None for folder-only steps.
JOURNEY: list[dict] = [
    {
        "id": "world",
        "num": "0",
        "title": "Invent your world",
        "short": "World",
        "why": "Decide what your game is about before writing code. Names and vibes are yours; the skill path stays shared.",
        "do": "Fill the form (or load a demo pack) and save. This writes my_world.json.",
        "where": "Browser",
        "endpoint": "world_builder",
        "kind": "hub",
    },
    {
        "id": "playground",
        "num": "0.5",
        "title": "Feel the rules",
        "short": "Play",
        "why": "Click Care / Rest / Train so the hunger·energy·xp math is obvious before you code it.",
        "do": "Try each button a few times, then continue.",
        "where": "Browser",
        "endpoint": "playground",
        "kind": "hub",
    },
    {
        "id": "code_lab",
        "num": "1",
        "title": "Code Lab (Stage 1)",
        "short": "Code",
        "why": "Write the four functions that power every later stage. Hub runs the checks for you.",
        "do": "Fill TODOs → Run Checks until you see PASSED.",
        "where": "Browser",
        "endpoint": "code_lab",
        "kind": "hub",
    },
    {
        "id": "terminal",
        "num": "1.5",
        "title": "Terminal Dojo",
        "short": "Terminal",
        "why": "Same powers as the hub — but you type the commands. This unlocks independence for Stages 2–6.",
        "do": "Earn all 5 belts (python → pip → run file → pytest).",
        "where": "Browser guide + real terminal",
        "endpoint": "terminal_dojo",
        "kind": "hub",
    },
    {
        "id": "stage2",
        "num": "2",
        "title": "Classes + save file",
        "short": "OOP",
        "why": "Upgrade the same game: many teammates, JSON persistence.",
        "do": "python stage_2_creature_oop/starter.py  then  pytest stage_2_creature_oop/test_stage_2.py -s",
        "where": "Folder + terminal",
        "endpoint": None,
        "folder": "stage_2_creature_oop",
        "kind": "folder",
        "skills": ["classes", "methods", "JSON save/load", "try/except"],
    },
    {
        "id": "stage3",
        "num": "3",
        "title": "Web portal",
        "short": "Web",
        "why": "Put your game in the browser with Flask + templates.",
        "do": "python stage_3_web_portal/starter.py  → open http://127.0.0.1:5000",
        "where": "Folder + terminal + browser",
        "endpoint": None,
        "folder": "stage_3_web_portal",
        "kind": "folder",
        "skills": ["HTTP routes", "HTML templates", "forms", "Flask"],
    },
    {
        "id": "stage4",
        "num": "4",
        "title": "Multiplayer database",
        "short": "DB",
        "why": "Accounts, passwords, leaderboard — real multi-user data.",
        "do": "python stage_4_multiplayer_db/starter.py",
        "where": "Folder + terminal + browser",
        "endpoint": None,
        "folder": "stage_4_multiplayer_db",
        "kind": "folder",
        "skills": ["SQLite", "SQLAlchemy", "password hashing", "sessions", "leaderboard queries"],
    },
    {
        "id": "stage5",
        "num": "5",
        "title": "Live API + deploy",
        "short": "API",
        "why": "JSON + fetch() for live updates; show friends (LAN or cloud).",
        "do": "python stage_5_live_fullstack/starter.py  · see DEPLOY.md",
        "where": "Folder + terminal + browser",
        "endpoint": None,
        "folder": "stage_5_live_fullstack",
        "kind": "folder",
        "skills": ["JSON APIs", "fetch()", "no-reload UI", "cloud deploy"],
    },
    {
        "id": "stage6",
        "num": "6",
        "title": "Bonus: talking characters",
        "short": "AI",
        "why": "Optional personality chat (offline or free Groq key).",
        "do": "python stage_6_ai_creature_chat/starter.py",
        "where": "Folder + terminal + browser",
        "endpoint": None,
        "folder": "stage_6_ai_creature_chat",
        "kind": "folder",
        "skills": ["prompt design", "API keys", "chat UX", "offline fallback"],
    },
]


def folder_stage_passed(step_id: str, progress: dict | None = None) -> bool:
    progress = progress or load_progress()
    return bool(progress.get("stages", {}).get(step_id))


def mark_folder_stage(step_id: str) -> dict:
    if step_id not in FOLDER_TESTS:
        return load_progress()
    return mark(f"stages.{step_id}", True)


def step_status(step_id: str, progress: dict | None = None) -> str:
    """Return done | current | locked | available."""
    progress = progress or load_progress()
    terminal_ready = terminal_level(progress) >= 5

    hub_done = {
        "world": bool(progress.get("world_saved")),
        "playground": bool(progress.get("playground_done")),
        "code_lab": bool(progress.get("code_lab_passed")),
        "terminal": terminal_ready,
    }

    folder_done = {sid: folder_stage_passed(sid, progress) for sid in FOLDER_TESTS}

    # Sequential prerequisites
    prereq = {
        "world": True,
        "playground": hub_done["world"],
        "code_lab": hub_done["playground"],
        "terminal": hub_done["code_lab"],
        "stage2": terminal_ready,
        "stage3": folder_done["stage2"],
        "stage4": folder_done["stage3"],
        "stage5": folder_done["stage4"],
        "stage6": folder_done["stage5"],
    }

    if step_id in hub_done:
        if hub_done[step_id]:
            return "done"
        if prereq[step_id]:
            return "current"
        return "locked"

    if step_id in folder_done:
        if folder_done[step_id]:
            return "done"
        if not prereq[step_id]:
            return "locked"
        # Sequential: only one folder stage is unlocked at a time → mark it current.
        return "current"

    return "locked"


def annotate_journey(progress: dict | None = None) -> list[dict]:
    progress = progress or load_progress()
    out = []
    for i, step in enumerate(JOURNEY):
        item = dict(step)
        item["status"] = step_status(step["id"], progress)
        item["next"] = JOURNEY[i + 1] if i + 1 < len(JOURNEY) else None
        out.append(item)
    return out


def step_by_id(step_id: str, progress: dict | None = None) -> dict:
    for step in annotate_journey(progress):
        if step["id"] == step_id:
            return step
    return annotate_journey(progress)[0]


def current_step(progress: dict | None = None) -> dict:
    steps = annotate_journey(progress)
    for step in steps:
        if step["status"] == "current":
            return step
    for step in steps:
        if step["status"] == "available":
            return step
    return steps[-1]


def next_after(step_id: str, progress: dict | None = None) -> dict | None:
    steps = annotate_journey(progress)
    ids = [s["id"] for s in steps]
    if step_id not in ids:
        return None
    i = ids.index(step_id)
    if i + 1 < len(steps):
        return steps[i + 1]
    return None
