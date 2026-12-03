"""Automated Quest Verification for Stage 0 — your world passport."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from shared.world_loader import load_world, world_paths  # noqa: E402


def test_stage_0_world_passport():
    existing = [p for p in world_paths() if p.exists()]
    assert existing, (
        "Create my_world.json in the repo root (copy from stage_0 or demo_world/)!"
    )

    world = load_world()

    theme = str(world.get("theme", "")).strip()
    assert theme and theme.lower() not in {"name your world here", "untitled"}, (
        "Give your world a real theme name in my_world.json!"
    )

    entity = str(world.get("entity_word", "")).strip()
    assert entity, "Set entity_word (pet, chef, pilot, skater, hero...)."

    types = world.get("types") or []
    assert isinstance(types, list) and len(types) >= 3, "Add at least 3 character types!"
    assert all(str(t).strip() for t in types), "Every type needs a non-empty name."

    for key in ("hunger", "energy", "xp"):
        assert key in world.get("stats", {}), f"Keep engine stat key '{key}' (you may rename its label)."
        label = str(world["stats"][key].get("label", "")).strip()
        assert label, f"Give stats.{key}.label a display name for your world."

    for key in ("feed", "rest", "train"):
        assert key in world.get("actions", {}), f"Keep action key '{key}' (you may rename its label)."
        label = str(world["actions"][key].get("label", "")).strip()
        assert label, f"Give actions.{key}.label a display name."

    # Creative path encouragement (soft): notes can be empty, but welcome should feel owned
    welcome = str(world.get("flavor", {}).get("welcome", "")).strip()
    assert welcome, "Write flavor.welcome — this greets players in Stage 1!"

    # Prove the file is valid JSON on disk (not just defaults)
    raw_path = existing[0]
    raw = json.loads(raw_path.read_text(encoding="utf-8"))
    assert "theme" in raw

    print(f"\n🎨 WORLD PASSPORT STAMPED: {theme}!")
    print(f"   Entity: {entity} | Types: {', '.join(types)}")
    print("   Rank Up: Worldbuilder! Creative Path unlocked — head to Stage 1.")
