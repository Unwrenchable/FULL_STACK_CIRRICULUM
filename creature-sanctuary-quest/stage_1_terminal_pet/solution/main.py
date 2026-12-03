"""Stage 1 Reference Solution."""


def create_creature(name: str, species: str) -> dict:
    return {
        "name": name,
        "species": species,
        "hunger": 50,
        "energy": 50,
        "xp": 0,
    }


def feed_creature(pet: dict) -> dict:
    pet["hunger"] = max(0, pet["hunger"] - 20)
    pet["xp"] += 10
    return pet


def rest_creature(pet: dict) -> dict:
    pet["energy"] = min(100, pet["energy"] + 25)
    pet["hunger"] = min(100, pet["hunger"] + 10)
    return pet


def train_creature(pet: dict) -> dict:
    if pet["energy"] >= 20:
        pet["energy"] -= 20
        pet["hunger"] = min(100, pet["hunger"] + 15)
        pet["xp"] += 30
    else:
        print(f"💤 {pet['name']} is too tired to train!")
    return pet


def show_status(pet: dict) -> None:
    print(f"\n🐾 {pet['name']} the {pet['species']}")
    print(f"   🍖 Hunger: {pet['hunger']}/100 | ⚡ Energy: {pet['energy']}/100 | ⭐ XP: {pet['xp']}")


def game_loop() -> None:
    print("=" * 48)
    print("🥚 Welcome to the Virtual Creature Sanctuary!")
    print("   Stage 1 — Terminal Pet Edition (Solution)")
    print("=" * 48)
    name = input("Name your creature: ").strip() or "Sparky"
    species = input("Choose a species (Dragon, Fox, Slime): ").strip() or "Dragon"

    pet = create_creature(name, species)
    print(f"\n✨ {pet['name']} the {pet['species']} hatched!")

    while True:
        show_status(pet)
        print("\nChoose an action: [1] Feed  [2] Rest  [3] Train  [4] Quit")
        choice = input("> ").strip()

        if choice == "1":
            feed_creature(pet)
            print("🍎 Nom nom! Hunger down, XP up!")
        elif choice == "2":
            rest_creature(pet)
            print("💤 Zzz… energy restored.")
        elif choice == "3":
            before_xp = pet["xp"]
            train_creature(pet)
            if pet["xp"] > before_xp:
                print("💪 Great training session!")
        elif choice == "4":
            print(f"👋 See you next time, {pet['name']}!")
            break
        else:
            print("❓ Invalid choice. Pick 1, 2, 3, or 4.")


if __name__ == "__main__":
    game_loop()
