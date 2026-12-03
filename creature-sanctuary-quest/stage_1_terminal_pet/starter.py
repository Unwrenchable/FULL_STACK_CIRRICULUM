"""Stage 1: Terminal game engine — themed by my_world.json."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from shared.world_loader import action_label, load_world, stat_label, types_prompt  # noqa: E402


def create_creature(name: str, species: str) -> dict:
    """Create and return a new entity dictionary with starting stats."""
    # TODO 1: Return a dictionary with keys:
    # "name", "species", "hunger" (50), "energy" (50), and "xp" (0)
    # (Keep these engine keys — your world file only changes the labels players see!)
    pass


def feed_creature(pet: dict) -> dict:
    """Care action: lower need-stat and gain a little XP."""
    # TODO 2: Subtract 20 from pet["hunger"] (minimum 0) and add 10 to pet["xp"].
    # Hint: max(0, pet["hunger"] - 20) keeps hunger from going negative!
    return pet


def rest_creature(pet: dict) -> dict:
    """Rest action: restore energy (need may creep up)."""
    # TODO 3: Add 25 to pet["energy"] (maximum 100) and add 10 to pet["hunger"].
    # Hint: min(100, pet["energy"] + 25) caps energy at 100!
    return pet


def train_creature(pet: dict) -> dict:
    """Train action: big XP if they have enough energy."""
    # TODO 4: Check if pet["energy"] >= 20.
    # If yes: subtract 20 energy, add 15 hunger, and add 30 xp.
    # If no: print a tired message in YOUR world's voice!
    return pet


def show_status(pet: dict, world: dict | None = None) -> None:
    """Display stats using the player's world labels."""
    world = world or load_world()
    entity = world.get("entity_word", "hero")
    print(f"\n🎮 {pet['name']} the {pet['species']} ({entity})")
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
    print(f"\n✨ {pet['name']} the {pet['species']} {hatch}")

    feed_l = action_label(world, "feed")
    rest_l = action_label(world, "rest")
    train_l = action_label(world, "train")

    while True:
        show_status(pet, world)
        print(f"\nChoose: [1] {feed_l}  [2] {rest_l}  [3] {train_l}  [4] Quit")
        # Creative Path idea: invent menu [5] in a comment — code it in a later stage!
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
