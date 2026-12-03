"""Stage 3 Reference Solution."""
import json
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for

_BASE = Path(__file__).resolve().parent
_TEMPLATES = _BASE / "templates" if (_BASE / "templates").is_dir() else _BASE.parent / "templates"
_DEFAULT_SAVE = _BASE.parent / "save_data.json" if _BASE.name == "solution" else _BASE / "save_data.json"

app = Flask(__name__, template_folder=str(_TEMPLATES))
SAVE_FILE = _DEFAULT_SAVE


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
    team = load_team()
    return render_template("index.html", creatures=team)


@app.route("/hatch", methods=["POST"])
def hatch():
    name = request.form.get("name", "").strip()
    species = request.form.get("species", "Dragon")
    if name:
        team = load_team()
        team.append(Creature(name, species))
        save_team(team)
    return redirect(url_for("index"))


@app.route("/action/<int:index>/<move>", methods=["POST"])
def action(index: int, move: str):
    team = load_team()
    if 0 <= index < len(team):
        if move == "feed":
            team[index].feed()
        elif move == "rest":
            team[index].rest()
        save_team(team)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
