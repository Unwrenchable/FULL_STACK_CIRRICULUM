"""Stage 5: Full-Stack Creature Sanctuary (JSON REST API + Live JS UI)."""
import os
from pathlib import Path

from flask import Flask, jsonify, redirect, render_template, request, session, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-sanctuary-secret-key")
db_path = Path(__file__).parent / "live_sanctuary.db"
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", f"sqlite:///{db_path}")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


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
            db.session.add(Creature(name="Nova", species="Phoenix", user_id=user.id))
            db.session.commit()
        session["user_id"] = user.id
    user = db.session.get(User, session["user_id"])
    return render_template("live_dashboard.html", user=user, creatures=user.creatures)


@app.route("/hatch", methods=["POST"])
def hatch():
    name = request.form.get("name", "").strip()
    species = request.form.get("species", "Dragon")
    if name and "user_id" in session:
        db.session.add(Creature(name=name, species=species, user_id=session["user_id"]))
        db.session.commit()
    return redirect(url_for("dashboard"))


@app.route("/api/feed/<int:creature_id>", methods=["POST"])
def api_feed(creature_id: int):
    """Friendly alias — same as /api/action/<id>/feed."""
    return api_action(creature_id, "feed")


@app.route("/api/action/<int:creature_id>/<move>", methods=["POST"])
def api_action(creature_id: int, move: str):
    """JSON API endpoint called by JavaScript fetch() without reloading the page."""
    pet = db.session.get(Creature, creature_id)
    if not pet:
        return jsonify({"error": "Creature not found"}), 404

    # TODO 1: If move == "feed": pet.feed()
    #         Elif move == "rest": pet.rest()
    #         Else: return jsonify({"error": "Unknown move"}), 400
    # Then: db.session.commit()
    # Finally: return jsonify(pet.to_json())
    return jsonify({"error": "TODO 1 not finished yet"}), 400


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"⚡ Live Sanctuary API on http://0.0.0.0:{port}")
    app.run(host="0.0.0.0", port=port, debug=True)
