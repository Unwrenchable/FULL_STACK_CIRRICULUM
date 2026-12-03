"""Stage 1 Core Path — engine contracts (theme-agnostic)."""
import sys
from pathlib import Path

_STAGE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_STAGE_DIR))
sys.modules.pop("starter", None)

from starter import create_creature, feed_creature, rest_creature, train_creature  # noqa: E402


def test_stage_1_engine_contract():
    # Any names/types are welcome — Creative Path owns the fiction.
    pet = create_creature("Kai", "Comet Scout")
    assert isinstance(pet, dict), "create_creature must return a dictionary!"
    for key in ("name", "species", "hunger", "energy", "xp"):
        assert key in pet, f"Engine dict must include '{key}' (labels live in my_world.json)."

    assert pet["name"] == "Kai"
    assert pet["species"] == "Comet Scout"
    assert pet["hunger"] == 50
    assert pet["energy"] == 50
    assert pet["xp"] == 0

    feed_creature(pet)
    assert pet["hunger"] == 30
    assert pet["xp"] == 10

    pet["hunger"] = 10
    feed_creature(pet)
    assert pet["hunger"] == 0, "Need-stat must never go below 0."

    pet["hunger"] = 30
    pet["energy"] = 50
    pet["xp"] = 10
    rest_creature(pet)
    assert pet["energy"] == 75
    assert pet["hunger"] == 40

    pet["energy"] = 90
    rest_creature(pet)
    assert pet["energy"] == 100, "Energy must cap at 100."

    pet["energy"] = 75
    pet["hunger"] = 40
    pet["xp"] = 10
    train_creature(pet)
    assert pet["energy"] == 55
    assert pet["xp"] == 40

    pet["energy"] = 10
    xp_before = pet["xp"]
    train_creature(pet)
    assert pet["xp"] == xp_before
    assert pet["energy"] == 10

    print("\n🎉 QUEST COMPLETE! Rank Up: Apprentice World Coder!")
    print("   Core Path engine locked. Creative Path: make the tired-message yours.")
    print("   Ready for Stage 2!")
