"""Stage 2 Core Path — OOP/JSON contracts (theme-agnostic)."""
import sys
from pathlib import Path

_STAGE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_STAGE_DIR))
sys.modules.pop("starter", None)

from starter import Creature, load_sanctuary, save_sanctuary  # noqa: E402


def test_stage_2_oop_and_json(tmp_path):
    # Fiction names are Creative Path — engine behavior is Core Path.
    c1 = Creature("Kai", "Comet Scout", energy=60, xp=90)
    c2 = Creature("Miso", "Pepperoni Knight", energy=60, xp=20)

    assert c1.name == "Kai"
    assert c1.species == "Comet Scout"
    assert c1.hunger == 50
    assert c1.energy == 60
    assert c1.xp == 90
    assert c1.level == 1

    assert c1.battle(c2) is True
    assert c1.energy == 35
    assert c2.energy == 35
    assert c1.xp == 130
    assert c2.xp == 60
    assert c1.level == 2, "At 130 XP, level should become 2!"

    tired = Creature("Nap", "Bench Breaker", energy=10)
    assert tired.battle(c2) is False
    assert tired.xp == 0

    blob = c1.to_dict()
    assert set(blob) >= {"name", "species", "hunger", "energy", "xp"}
    assert blob["name"] == "Kai"
    assert blob["xp"] == 130
    rebuilt = Creature.from_dict(blob)
    assert isinstance(rebuilt, Creature)
    assert rebuilt.name == "Kai"
    assert rebuilt.xp == 130
    assert rebuilt.level == 2

    test_save = tmp_path / "test_save.json"
    save_sanctuary([c1, c2], filepath=test_save)
    assert test_save.exists()

    loaded = load_sanctuary(filepath=test_save)
    assert len(loaded) == 2
    assert isinstance(loaded[0], Creature)
    assert loaded[0].name == "Kai"
    assert loaded[0].xp == 130
    assert loaded[1].name == "Miso"

    assert load_sanctuary(filepath=tmp_path / "missing.json") == []

    print("\n🏆 QUEST COMPLETE! Rank Up: Sanctuary Architect → World Systems Coder!")
    print("   Core Path saved. Creative Path: define what Challenge means in your story.")
    print("   Ready for Stage 3 (Web Portal)!")
