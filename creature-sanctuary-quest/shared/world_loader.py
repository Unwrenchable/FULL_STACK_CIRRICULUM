"""Load the student's invented world (or a friendly default)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

DEFAULT_WORLD = {
    "theme": "My Awesome Project",
    "tagline": "A game I invented myself!",
    "entity_word": "hero",
    "entity_word_plural": "heroes",
    "types": ["Spark", "Echo", "Pixel"],
    "default_name": "Rookie",
    "default_type": "Spark",
    "stats": {
        "hunger": {"label": "Need", "emoji": "🍖"},
        "energy": {"label": "Energy", "emoji": "⚡"},
        "xp": {"label": "XP", "emoji": "⭐"},
    },
    "actions": {
        "feed": {"label": "Care", "emoji": "🍎", "menu": "1"},
        "rest": {"label": "Rest", "emoji": "💤", "menu": "2"},
        "train": {"label": "Train", "emoji": "💪", "menu": "3"},
        "battle": {"label": "Challenge", "emoji": "⚔️", "menu": "6"},
    },
    "flavor": {
        "welcome": "Welcome to YOUR game world!",
        "hatch": "appeared in your world!",
        "quit": "See you next time!",
    },
    "creative_notes": "",
}


def world_paths() -> list[Path]:
    return [
        ROOT / "my_world.json",
        ROOT / "stage_0_invent_your_world" / "my_world.json",
    ]


def load_world() -> dict:
    """Return the student's world config. Falls back to a neutral default."""
    for path in world_paths():
        if path.exists():
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            merged = json.loads(json.dumps(DEFAULT_WORLD))
            _deep_update(merged, data)
            return merged
    return json.loads(json.dumps(DEFAULT_WORLD))


def _deep_update(base: dict, overlay: dict) -> None:
    for key, value in overlay.items():
        if isinstance(value, dict) and isinstance(base.get(key), dict):
            _deep_update(base[key], value)
        else:
            base[key] = value


def stat_label(world: dict, key: str) -> str:
    info = world.get("stats", {}).get(key, {})
    emoji = info.get("emoji", "")
    label = info.get("label", key)
    return f"{emoji} {label}".strip()


def action_label(world: dict, key: str) -> str:
    info = world.get("actions", {}).get(key, {})
    emoji = info.get("emoji", "")
    label = info.get("label", key)
    return f"{emoji} {label}".strip()


def types_prompt(world: dict) -> str:
    types = world.get("types") or ["Spark"]
    return ", ".join(types)
