"""Stage 2 Reference Solution."""
import json
from pathlib import Path

SAVE_FILE = Path(__file__).parent / "save_data.json"


class Creature:
    def __init__(self, name: str, species: str, hunger: int = 50, energy: int = 50, xp: int = 0):
        self.name = name
        self.species = species
        self.hunger = hunger
        self.energy = energy
        self.xp = xp

    @property
    def level(self) -> int:
        return (self.xp // 100) + 1

    def feed(self) -> None:
        self.hunger = max(0, self.hunger - 20)
        self.xp += 10

    def rest(self) -> None:
        self.energy = min(100, self.energy + 25)
        self.hunger = min(100, self.hunger + 10)

    def train(self) -> bool:
        if self.energy >= 20:
            self.energy -= 20
            self.hunger = min(100, self.hunger + 15)
            self.xp += 30
            return True
        return False

    def battle(self, opponent: "Creature") -> bool:
        if self.energy >= 25 and opponent.energy >= 25:
            self.energy -= 25
            opponent.energy -= 25
            self.xp += 40
            opponent.xp += 40
            return True
        return False

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "species": self.species,
            "hunger": self.hunger,
            "energy": self.energy,
            "xp": self.xp,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Creature":
        return cls(
            name=data["name"],
            species=data["species"],
            hunger=data.get("hunger", 50),
            energy=data.get("energy", 50),
            xp=data.get("xp", 0),
        )

    def status_line(self) -> str:
        return (
            f"🐾 {self.name} the {self.species} | "
            f"Lvl {self.level} | 🍖 {self.hunger} | ⚡ {self.energy} | ⭐ {self.xp}"
        )


def save_sanctuary(creatures: list[Creature], filepath: Path = SAVE_FILE) -> None:
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump([c.to_dict() for c in creatures], f, indent=2)


def load_sanctuary(filepath: Path = SAVE_FILE) -> list[Creature]:
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            raw = json.load(f)
        return [Creature.from_dict(item) for item in raw]
    except FileNotFoundError:
        return []


def _pick_creature(team: list[Creature], prompt: str) -> Creature | None:
    if not team:
        print("⚠️ No creatures yet — hatch one first!")
        return None
    for i, pet in enumerate(team, start=1):
        print(f"  [{i}] {pet.status_line()}")
    raw = input(prompt).strip()
    try:
        index = int(raw) - 1
    except ValueError:
        print("❓ Please type a number.")
        return None
    if 0 <= index < len(team):
        return team[index]
    print("❓ That creature number doesn't exist.")
    return None


def game_loop() -> None:
    print("=" * 52)
    print("🧬 Virtual Creature Sanctuary — Stage 2 (Solution)")
    print("=" * 52)
    team = load_sanctuary()
    print(f"📂 Loaded {len(team)} creature(s) from save file.")

    while True:
        print("\nMenu: [1] Hatch  [2] List  [3] Feed  [4] Rest  [5] Train  [6] Battle  [7] Save  [8] Quit")
        choice = input("> ").strip()

        if choice == "1":
            name = input("Creature name: ").strip() or "Blaze"
            species = input("Species (Dragon/Fox/Slime/Phoenix/Turtle): ").strip() or "Dragon"
            team.append(Creature(name, species))
            print(f"🥚 Hatched {name} the {species}!")

        elif choice == "2":
            if not team:
                print("🥚 Your sanctuary is empty. Hatch a creature!")
            else:
                for pet in team:
                    print(pet.status_line())

        elif choice == "3":
            pet = _pick_creature(team, "Feed which #? ")
            if pet:
                pet.feed()
                print(f"🍎 {pet.name} enjoyed a snack!")

        elif choice == "4":
            pet = _pick_creature(team, "Rest which #? ")
            if pet:
                pet.rest()
                print(f"💤 {pet.name} took a nap.")

        elif choice == "5":
            pet = _pick_creature(team, "Train which #? ")
            if pet:
                if pet.train():
                    print(f"💪 {pet.name} trained hard! Now Level {pet.level}.")
                else:
                    print(f"💤 {pet.name} is too tired to train!")

        elif choice == "6":
            if len(team) < 2:
                print("⚔️ Need at least 2 creatures to battle!")
                continue
            print("Choose fighter A:")
            a = _pick_creature(team, "Fighter A #? ")
            print("Choose fighter B:")
            b = _pick_creature(team, "Fighter B #? ")
            if a and b and a is not b:
                if a.battle(b):
                    print(f"⚔️ {a.name} vs {b.name} — both gained XP!")
                else:
                    print("😴 One (or both) creatures are too tired to battle.")
            elif a is b:
                print("❓ A creature can't battle itself!")

        elif choice == "7":
            save_sanctuary(team)
            print(f"💾 Saved {len(team)} creature(s) to {SAVE_FILE.name}!")

        elif choice == "8":
            save_sanctuary(team)
            print("💾 Progress saved. See you next time, Keeper!")
            break

        else:
            print("❓ Pick a number from 1–8.")


if __name__ == "__main__":
    game_loop()
