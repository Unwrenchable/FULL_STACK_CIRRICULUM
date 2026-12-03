"""One-page Scratch-style adventure Hub — building blocks before code."""
from __future__ import annotations

import json
import subprocess
import sys
import traceback
from pathlib import Path

from flask import Flask, jsonify, redirect, render_template, request, url_for

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from quest_hub.hints_data import (  # noqa: E402
    REFERENCE_CARDS,
    STEP_GOALS,
    STEP_HINTS,
    VOCAB_BY_STEP,
)
from quest_hub.progress import (  # noqa: E402
    STEP_ORDER,
    complete_step,
    goto_step,
    load_progress,
    mark,
    terminal_level,
)
from shared.world_loader import DEFAULT_WORLD, load_world  # noqa: E402

app = Flask(__name__)
app.secret_key = "quest-hub-local-learning-key"

WORLD_PATH = ROOT / "my_world.json"
DEMO_DIR = ROOT / "demo_world"


def _deep_update(base: dict, overlay: dict) -> None:
    for key, value in overlay.items():
        if isinstance(value, dict) and isinstance(base.get(key), dict):
            _deep_update(base[key], value)
        else:
            base[key] = value


@app.context_processor
def inject_globals():
    progress = load_progress()
    return {
        "progress": progress,
        "terminal_level": terminal_level(progress),
        "world": load_world(),
        "steps": STEP_ORDER,
        "step_i": STEP_ORDER.index(progress.get("step", "welcome"))
        if progress.get("step", "welcome") in STEP_ORDER
        else 0,
        "step_hints": STEP_HINTS,
        "step_goals": STEP_GOALS,
        "reference_cards": REFERENCE_CARDS,
        "vocab_by_step": VOCAB_BY_STEP,
    }


_CODE_LAB_TEMPLATE = """# Only change the insides of the functions.
# hunger / energy / xp are the engine words (your world gives them fun labels).

def create_creature(name: str, species: str) -> dict:
    # Make a backpack (dict) with name, species, hunger=50, energy=50, xp=0
    pass

def feed_creature(pet: dict) -> dict:
    # hunger goes down by 20 (not below 0). xp goes up by 10.
    return pet

def rest_creature(pet: dict) -> dict:
    # energy up by 25 (max 100). hunger up by 10.
    return pet

def train_creature(pet: dict) -> dict:
    # if energy >= 20: energy -20, hunger +15, xp +30
    return pet
"""


@app.route("/")
def home():
    """Single-page adventure — no tabs."""
    return render_template(
        "adventure.html",
        demos=_demo_names(),
        code_template=_CODE_LAB_TEMPLATE,
    )


def _demo_names() -> list[str]:
    if not DEMO_DIR.exists():
        return []
    return sorted(p.stem for p in DEMO_DIR.glob("*.json"))


# --- Legacy routes redirect into the one-pager ---
@app.route("/world")
@app.route("/playground")
@app.route("/code-lab")
@app.route("/terminal")
@app.route("/map")
@app.route("/curve")
def legacy_redirect():
    return redirect(url_for("home"))


@app.post("/api/goto/<step_id>")
def api_goto(step_id: str):
    data = goto_step(step_id)
    return jsonify({"ok": True, "step": data.get("step"), "completed": data.get("completed")})


@app.post("/api/complete/<step_id>")
def api_complete(step_id: str):
    data = complete_step(step_id)
    return jsonify({"ok": True, "step": data.get("step"), "completed": data.get("completed")})


@app.post("/api/world")
def api_world():
    if request.is_json:
        body = request.get_json(silent=True) or {}
        theme = str(body.get("theme", "My World")).strip() or "My World"
        entity = str(body.get("entity_word", "hero")).strip() or "hero"
        types = body.get("types") or ["Spark", "Echo", "Pixel"]
        pack = body.get("pack") or ""
    else:
        theme = request.form.get("theme", "My World").strip() or "My World"
        entity = request.form.get("entity_word", "hero").strip() or "hero"
        types_raw = request.form.get("types", "")
        types = [t.strip() for t in types_raw.split(",") if t.strip()] or ["Spark", "Echo", "Pixel"]
        pack = request.form.get("pack") or ""

    if pack:
        src = DEMO_DIR / f"{Path(pack).name}.json"
        if src.exists():
            WORLD_PATH.write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
            # overlay theme rename if provided
            world = json.loads(WORLD_PATH.read_text(encoding="utf-8"))
            if theme and theme != "My World":
                world["theme"] = theme
            WORLD_PATH.write_text(json.dumps(world, indent=2), encoding="utf-8")
            data = complete_step("world")
            return jsonify({"ok": True, "world": load_world(), "step": data["step"], "completed": data["completed"]})

    world = json.loads(json.dumps(DEFAULT_WORLD))
    overlay = {
        "theme": theme,
        "tagline": f"A game about {entity}s that I invented!",
        "entity_word": entity,
        "entity_word_plural": entity + "s",
        "types": types[:5] if isinstance(types, list) else ["Spark", "Echo", "Pixel"],
        "default_name": "Rookie",
        "default_type": (types[0] if isinstance(types, list) and types else "Spark"),
        "flavor": {
            "welcome": f"Welcome to {theme}!",
            "hatch": "joined your team!",
            "quit": "See you next time!",
        },
    }
    _deep_update(world, overlay)
    WORLD_PATH.write_text(json.dumps(world, indent=2), encoding="utf-8")
    data = complete_step("world")
    return jsonify({"ok": True, "world": load_world(), "step": data["step"], "completed": data["completed"]})


@app.post("/api/code-lab")
def api_code_lab():
    code = (request.get_json(silent=True) or {}).get("code") or request.form.get("code", "")
    result = _run_stage1_lab(code)
    if result.get("passed"):
        complete_step("code_lab")
        lab_out = ROOT / "stage_1_terminal_pet" / "lab_submission.py"
        lab_out.write_text(code, encoding="utf-8")
        # Critical: Terminal belts + pytest run starter.py — sync the lab so day-one learners don't cliff.
        synced = _sync_lab_into_starter(code)
        result["synced_starter"] = synced
        if synced:
            result["log"] = list(result.get("log") or []) + [
                "✓ Saved into stage_1_terminal_pet/starter.py — Terminal belts will use your code."
            ]
    return jsonify(result)


@app.get("/api/stages")
def api_stages():
    """Folder-stage progress for the graduate roadmap."""
    progress = load_progress()
    from quest_hub.journey import annotate_journey, folder_stage_passed

    stages = []
    for step in annotate_journey(progress):
        if step.get("kind") != "folder":
            continue
        stages.append(
            {
                "id": step["id"],
                "num": step["num"],
                "title": step["title"],
                "short": step["short"],
                "why": step["why"],
                "do": step["do"],
                "folder": step.get("folder"),
                "skills": step.get("skills") or [],
                "status": step["status"],
                "passed": folder_stage_passed(step["id"], progress),
            }
        )
    return jsonify({"ok": True, "stages": stages, "stages_done": progress.get("stages", {})})


@app.post("/api/check-stage/<stage_id>")
def api_check_stage(stage_id: str):
    """Run that stage's pytest and mark it done when green."""
    from quest_hub.journey import FOLDER_TESTS, mark_folder_stage

    if stage_id not in FOLDER_TESTS:
        return jsonify({"ok": False, "error": "Unknown stage"}), 404
    progress = load_progress()
    from quest_hub.journey import step_status

    status = step_status(stage_id, progress)
    if status == "locked":
        return jsonify({"ok": False, "error": "Finish the previous stage first"}), 400

    test_rel = FOLDER_TESTS[stage_id]
    test_path = ROOT / test_rel
    try:
        proc = subprocess.run(
            [sys.executable, "-m", "pytest", str(test_path), "-q", "--tb=line"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            timeout=120,
        )
    except Exception as exc:
        return jsonify({"ok": False, "passed": False, "log": str(exc)}), 500

    out = (proc.stdout or "") + (proc.stderr or "")
    passed = proc.returncode == 0
    if passed:
        progress = mark_folder_stage(stage_id)
    return jsonify(
        {
            "ok": True,
            "passed": passed,
            "log": out[-2500:],
            "stages_done": progress.get("stages", {}),
            "status": step_status(stage_id, progress) if passed else status,
        }
    )


@app.post("/api/terminal/<belt>")
def api_terminal(belt: str):
    allowed = {
        "meet_terminal",
        "python_version",
        "pip_install",
        "run_stage1",
        "run_pytest",
    }
    if belt not in allowed:
        return jsonify({"ok": False}), 400
    progress = load_progress()
    order = ["meet_terminal", "python_version", "pip_install", "run_stage1", "run_pytest"]
    idx = order.index(belt)
    if idx > 0 and not progress["terminal"].get(order[idx - 1]):
        return jsonify({"ok": False, "error": "Finish the earlier belt first"}), 400
    mark(f"terminal.{belt}", True)
    if belt == "run_pytest":
        complete_step("terminal")
        complete_step("graduate")
    return jsonify({"ok": True, "level": terminal_level()})


@app.post("/api/check-python")
def api_check_python():
    try:
        out = subprocess.check_output([sys.executable, "--version"], text=True, timeout=10)
        mark("terminal.python_version", True)
        return jsonify({"ok": True, "version": out.strip()})
    except Exception as exc:
        return jsonify({"ok": False, "error": str(exc)}), 500


_STARTER_PREFIX = '''"""Stage 1: Terminal game engine — themed by my_world.json.
Synced from Quest Hub Code Lab when you pass Check my code.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from shared.world_loader import action_label, load_world, stat_label, types_prompt  # noqa: E402


'''

_STARTER_SUFFIX = '''

def show_status(pet: dict, world: dict | None = None) -> None:
    """Display stats using the player's world labels."""
    world = world or load_world()
    entity = world.get("entity_word", "hero")
    print(f"\\n🎮 {pet['name']} the {pet['species']} ({entity})")
    print(
        f"   {stat_label(world, 'hunger')}: {pet['hunger']}/100 | "
        f"{stat_label(world, 'energy')}: {pet['energy']}/100 | "
        f"{stat_label(world, 'xp')}: {pet['xp']}"
    )


def game_loop() -> None:
    """Main interactive loop — story comes from my_world.json."""
    world = load_world()
    entity = world.get("entity_word", "hero")
    print("=" * 48)
    print(f"🎨 {world.get('theme', 'Your Game')}")
    print(f"   {world.get('tagline', '')}")
    print("   Stage 1 — Terminal Edition")
    print("=" * 48)
    print(world.get("flavor", {}).get("welcome", "Let's play!"))

    name = input(f"Name your {entity}: ").strip() or world.get("default_name", "Rookie")
    species = (
        input(f"Choose a type ({types_prompt(world)}): ").strip()
        or world.get("default_type", "Spark")
    )

    pet = create_creature(name, species)
    if not pet:
        print("⚠️ Finish TODO 1 in starter.py before playing!")
        return

    hatch = world.get("flavor", {}).get("hatch", "is ready!")
    print(f"\\n✨ {pet['name']} the {pet['species']} {hatch}")

    feed_l = action_label(world, "feed")
    rest_l = action_label(world, "rest")
    train_l = action_label(world, "train")

    while True:
        show_status(pet, world)
        print(f"\\nChoose: [1] {feed_l}  [2] {rest_l}  [3] {train_l}  [4] Quit")
        choice = input("> ").strip()

        if choice == "1":
            feed_creature(pet)
            print(f"{feed_l} — progress!")
        elif choice == "2":
            rest_creature(pet)
            print(f"{rest_l} — recharged a bit.")
        elif choice == "3":
            before_xp = pet.get("xp", 0)
            train_creature(pet)
            if pet.get("xp", 0) > before_xp:
                print(f"{train_l} — nice gains!")
        elif choice == "4":
            print(world.get("flavor", {}).get("quit", f"Bye, {pet['name']}!"))
            print("🎯 pytest stage_1_terminal_pet/test_stage_1.py -s")
            break
        else:
            print("❓ Pick 1, 2, 3, or 4.")


if __name__ == "__main__":
    game_loop()
'''


def _sync_lab_into_starter(code: str) -> bool:
    """Merge Code Lab function bodies into starter.py for terminal + pytest."""
    needed = ("create_creature", "feed_creature", "rest_creature", "train_creature")
    # Keep only the four engine functions (strip comments-only preamble is fine).
    body = code.strip() + "\n"
    if not all(f"def {name}" in body for name in needed):
        return False
    starter = ROOT / "stage_1_terminal_pet" / "starter.py"
    starter.write_text(_STARTER_PREFIX + body + _STARTER_SUFFIX, encoding="utf-8")
    return True


def _run_stage1_lab(code: str) -> dict:
    forbidden = ("import ", "__", "open(", "exec(", "eval(", "subprocess", "Path(")
    for bad in forbidden:
        if bad in code:
            return {"passed": False, "log": [f"Blocked for safety: `{bad}` isn't allowed here."]}

    ns: dict = {}
    try:
        compiled = compile(code, "<code_lab>", "exec")
        exec(
            compiled,
            {
                "__builtins__": {
                    "range": range,
                    "min": min,
                    "max": max,
                    "print": print,
                    "dict": dict,
                    "str": str,
                    "int": int,
                    "bool": bool,
                    "len": len,
                }
            },
            ns,
        )
    except Exception as exc:
        return {"passed": False, "log": [f"Python got confused: {exc}", traceback.format_exc(limit=1)]}

    needed = ["create_creature", "feed_creature", "rest_creature", "train_creature"]
    missing = [n for n in needed if n not in ns or not callable(ns[n])]
    if missing:
        return {"passed": False, "log": [f"Still need to finish: {', '.join(missing)}"]}

    log: list[str] = []
    try:
        pet = ns["create_creature"]("Kai", "Spark")
        assert isinstance(pet, dict)
        assert pet.get("hunger") == 50 and pet.get("energy") == 50 and pet.get("xp") == 0
        log.append("✓ create works")
        ns["feed_creature"](pet)
        assert pet["hunger"] == 30 and pet["xp"] == 10
        log.append("✓ feed works")
        pet.update({"hunger": 30, "energy": 50, "xp": 10})
        ns["rest_creature"](pet)
        assert pet["energy"] == 75
        log.append("✓ rest works")
        pet.update({"energy": 75, "hunger": 40, "xp": 10})
        ns["train_creature"](pet)
        assert pet["energy"] == 55 and pet["xp"] == 40
        log.append("✓ train works")
        log.append("🎉 You built the engine!")
        return {"passed": True, "log": log}
    except AssertionError:
        log.append("Hmm — one check failed. Look at the block recipes again.")
        return {"passed": False, "log": log}
    except Exception as exc:
        log.append(f"Runtime oops: {exc}")
        return {"passed": False, "log": log}


@app.get("/health")
def health():
    return {"ok": True, "hub": "adventure"}


if __name__ == "__main__":
    print("Quest Adventure → http://127.0.0.1:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)
