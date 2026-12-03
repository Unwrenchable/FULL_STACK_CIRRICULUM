"""Stage 3: Virtual Creature Sanctuary Web Portal (Flask + Jinja2)."""
import json
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)
SAVE_FILE = Path(__file__).parent / "save_data.json"


class Creature:
    """Same creature brain as Stage 2 — now shown on a web page!"""

    def __init__(self, name: str, species: str, hunger: int = 50, energy: int = 50, xp: int = 0):
        self.name = name
        self.species = species
        self.hunger = hunger
        self.energy = energy
        self.xp = xp

    @property
    def level(self) -> int:
        return (self.xp // 100) + 1

    @property
    def avatar(self) -> str:
        icons = {"Dragon": "🐉", "Fox": "🦊", "Slime": "🟢", "Phoenix": "🔥", "Turtle": "🐢"}
        return icons.get(self.species, "🐾")

    def feed(self) -> None:
        self.hunger = max(0, self.hunger - 20)
        self.xp += 10

    def rest(self) -> None:
        self.energy = min(100, self.energy + 25)
        self.hunger = min(100, self.hunger + 10)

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


def get_save_path() -> Path:
    """Tests can override the save file with app.config['SAVE_FILE']."""
    return Path(app.config.get("SAVE_FILE", SAVE_FILE))


def load_team() -> list[Creature]:
    try:
        with open(get_save_path(), "r", encoding="utf-8") as f:
            return [Creature.from_dict(item) for item in json.load(f)]
    except FileNotFoundError:
        return [Creature("Sparky", "Dragon")]


def save_team(team: list[Creature]) -> None:
    with open(get_save_path(), "w", encoding="utf-8") as f:
        json.dump([c.to_dict() for c in team], f, indent=2)


@app.route("/")
def index():
    """Render the main sanctuary dashboard."""
    # TODO 1: Load the team with load_team() and return
    # render_template("index.html", creatures=team)
    return "TODO 1: Render index.html here!"


@app.route("/hatch", methods=["POST"])
def hatch():
    """Hatch a new creature from the web form."""
    # TODO 2: Grab `name` and `species` from request.form (use .get + .strip()).
    # If name is not empty: load_team(), append Creature(name, species), save_team().
    # Always finish with: return redirect(url_for("index"))
    return redirect(url_for("index"))


@app.route("/action/<int:index>/<move>", methods=["POST"])
def action(index: int, move: str):
    """Apply 'feed' or 'rest' to a specific creature by list index."""
    # TODO 3: Load the team. If 0 <= index < len(team):
    #   call team[index].feed() when move == "feed"
    #   call team[index].rest() when move == "rest"
    # Then save_team(team) and redirect(url_for("index")).
    return redirect(url_for("index"))


if __name__ == "__main__":
    print("🌐 Sanctuary Portal starting on http://0.0.0.0:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)
