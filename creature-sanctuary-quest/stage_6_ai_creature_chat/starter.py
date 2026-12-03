"""Stage 6 (Bonus): Creatures that talk — offline personalities + optional free Groq LLM."""
import json
import os
import urllib.error
import urllib.request
from pathlib import Path

from flask import Flask, jsonify, redirect, render_template, request, session, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-sanctuary-secret-key")
db_path = Path(__file__).parent / "chat_sanctuary.db"
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", f"sqlite:///{db_path}")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# TODO 1: Fill in a short personality line for each species (1 sentence voice).
PERSONALITIES = {
    "Dragon": "speaks like a proud, dramatic storyteller who loves treasure",
    "Fox": "",  # TODO 1a: clever / witty voice
    "Phoenix": "",  # TODO 1b: warm / hopeful voice
    "Turtle": "",  # TODO 1c: calm / wise / slow voice
    "Slime": "",  # TODO 1d: silly / bouncy voice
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
    """Build a fun reply without calling the internet."""
    # TODO 2: Use PERSONALITIES.get(pet.species, "is a friendly creature")
    # Return a short string that includes pet.name and reacts to `message`.
    # Example shape (spaceship theme): f"{ship.name} beeps: Fuel is fine. You said '{message}'!"
    return f"{pet.name} stares blankly. (Finish TODO 2!)"


def chat_with_llm(pet: Creature, message: str) -> tuple[str, str]:
    """Return (reply, source) where source is 'llm' or 'offline'."""
    api_key = os.environ.get("GROQ_API_KEY", "").strip()
    if not api_key:
        return chat_offline(pet, message), "offline"

    # TODO 3: Build a system prompt that includes pet.name, pet.species, level,
    # and PERSONALITIES.get(pet.species, ...). Keep replies under 2 sentences.
    # Then POST to Groq (already sketched below). On any error, fall back offline.
    personality = PERSONALITIES.get(pet.species, "is a friendly creature")
    system_prompt = (
        f"You are {pet.name}, a level {pet.level} {pet.species} who {personality}. "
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
    except (urllib.error.URLError, urllib.error.HTTPError, KeyError, IndexError, TimeoutError):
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
    """JSON chat endpoint used by the Talk button."""
    pet = db.session.get(Creature, creature_id)
    if not pet:
        return jsonify({"error": "Creature not found"}), 404

    body = request.get_json(silent=True) or {}
    message = (body.get("message") or "").strip()
    if not message:
        return jsonify({"error": "message is required"}), 400

    # TODO 4: Call chat_with_llm(pet, message) and return
    # jsonify({"reply": reply, "source": source, "creature": pet.name})
    return jsonify({"error": "TODO 4 not finished yet"}), 400


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"🗣️ Creature Chat Sanctuary on http://0.0.0.0:{port}")
    print("   Tip: set GROQ_API_KEY for live AI voices (optional).")
    app.run(host="0.0.0.0", port=port, debug=True)
