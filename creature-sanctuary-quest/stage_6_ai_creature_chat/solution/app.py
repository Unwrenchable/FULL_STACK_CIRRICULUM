"""Stage 6 Reference Solution — offline personalities + optional Groq LLM."""
import json
import os
import urllib.error
import urllib.request
from pathlib import Path

from flask import Flask, jsonify, redirect, render_template, request, session, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash

_BASE = Path(__file__).resolve().parent
_TEMPLATES = _BASE / "templates" if (_BASE / "templates").is_dir() else _BASE.parent / "templates"
_DB_DIR = _BASE.parent if _BASE.name == "solution" else _BASE
db_path = _DB_DIR / "chat_sanctuary.db"

app = Flask(__name__, template_folder=str(_TEMPLATES))
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-sanctuary-secret-key")
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", f"sqlite:///{db_path}")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

PERSONALITIES = {
    "Dragon": "speaks like a proud, dramatic storyteller who loves treasure",
    "Fox": "speaks like a clever trickster who loves riddles and snacks",
    "Phoenix": "speaks with warm hope, like sunshine after a storm",
    "Turtle": "speaks slowly and wisely, like an ancient garden guardian",
    "Slime": "speaks in silly bouncy blurps and giggles",
}


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(40), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    creatures = db.relationship("Creature", backref="owner", lazy=True)


class Creature(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(40), nullable=False)
    species = db.Column(db.String(30), nullable=False)
    hunger = db.Column(db.Integer, default=50)
    energy = db.Column(db.Integer, default=50)
    xp = db.Column(db.Integer, default=0)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

    @property
    def level(self) -> int:
        return (self.xp // 100) + 1

    def feed(self) -> None:
        self.hunger = max(0, self.hunger - 20)
        self.xp += 10

    def rest(self) -> None:
        self.energy = min(100, self.energy + 25)
        self.hunger = min(100, self.hunger + 10)

    def to_json(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "species": self.species,
            "hunger": self.hunger,
            "energy": self.energy,
            "xp": self.xp,
            "level": self.level,
        }


def chat_offline(pet: Creature, message: str) -> str:
    personality = PERSONALITIES.get(pet.species, "is a friendly creature")
    mood = "hungry" if pet.hunger > 70 else "energetic" if pet.energy > 60 else "cozy"
    return (
        f"{pet.name} the {pet.species} ({personality}) wiggles and says: "
        f"I'm feeling {mood} at level {pet.level}! You told me '{message}' — "
        f"that means a lot to me."
    )


def chat_with_llm(pet: Creature, message: str) -> tuple[str, str]:
    api_key = os.environ.get("GROQ_API_KEY", "").strip()
    if not api_key:
        return chat_offline(pet, message), "offline"

    personality = PERSONALITIES.get(pet.species, "is a friendly creature")
    system_prompt = (
        f"You are {pet.name}, a level {pet.level} {pet.species} who {personality}. "
        f"Stats: hunger={pet.hunger}, energy={pet.energy}, xp={pet.xp}. "
        "Stay in character. Reply in 1-2 short kid-friendly sentences."
    )
    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": message},
        ],
        "temperature": 0.8,
        "max_tokens": 120,
    }
    req = urllib.request.Request(
        "https://api.groq.com/openai/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        reply = data["choices"][0]["message"]["content"].strip()
        return reply, "llm"
    except (urllib.error.URLError, urllib.error.HTTPError, KeyError, IndexError, TimeoutError, json.JSONDecodeError):
        return chat_offline(pet, message), "offline"


with app.app_context():
    db.create_all()


@app.route("/")
def dashboard():
    if "user_id" not in session:
        user = User.query.filter_by(username="demo_keeper").first()
        if not user:
            user = User(username="demo_keeper", password_hash=generate_password_hash("demo"))
            db.session.add(user)
            db.session.commit()
            db.session.add(Creature(name="Nova", species="Phoenix", user_id=user.id, xp=120))
            db.session.commit()
        session["user_id"] = user.id
    user = db.session.get(User, session["user_id"])
    return render_template("talk_dashboard.html", user=user, creatures=user.creatures)


@app.route("/hatch", methods=["POST"])
def hatch():
    name = request.form.get("name", "").strip()
    species = request.form.get("species", "Dragon")
    if name and "user_id" in session:
        db.session.add(Creature(name=name, species=species, user_id=session["user_id"]))
        db.session.commit()
    return redirect(url_for("dashboard"))


@app.route("/api/action/<int:creature_id>/<move>", methods=["POST"])
def api_action(creature_id: int, move: str):
    pet = db.session.get(Creature, creature_id)
    if not pet:
        return jsonify({"error": "Creature not found"}), 404
    if move == "feed":
        pet.feed()
    elif move == "rest":
        pet.rest()
    else:
        return jsonify({"error": "Unknown move"}), 400
    db.session.commit()
    return jsonify(pet.to_json())


@app.route("/api/chat/<int:creature_id>", methods=["POST"])
def api_chat(creature_id: int):
    pet = db.session.get(Creature, creature_id)
    if not pet:
        return jsonify({"error": "Creature not found"}), 404
    body = request.get_json(silent=True) or {}
    message = (body.get("message") or "").strip()
    if not message:
        return jsonify({"error": "message is required"}), 400
    reply, source = chat_with_llm(pet, message)
    return jsonify({"reply": reply, "source": source, "creature": pet.name})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
