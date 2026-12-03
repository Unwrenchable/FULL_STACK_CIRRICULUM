"""Stage 4: Multiplayer Creature Sanctuary with SQLite & Auth."""
from pathlib import Path

from flask import Flask, redirect, render_template, request, session, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.config["SECRET_KEY"] = "sanctuary-secret-quest-key"
db_path = Path(__file__).parent / "sanctuary.db"
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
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
    # TODO 1: Keep this foreign key — it links each creature to one User.
    # Practice: explain to a friend why every creature needs a user_id!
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


with app.app_context():
    db.create_all()


@app.route("/")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))
    user = db.session.get(User, session["user_id"])
    if not user:
        session.clear()
        return redirect(url_for("login"))
    return render_template("dashboard.html", user=user, creatures=user.creatures)


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        # TODO 2: If username+password are filled AND the username is free
        # (User.query.filter_by(username=username).first() is None):
        #   create User(username=..., password_hash=generate_password_hash(password))
        #   db.session.add(user); db.session.commit()
        #   session["user_id"] = user.id
        #   return redirect(url_for("dashboard"))
        pass
    return render_template("auth.html", mode="Register")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        # TODO 3: Find the user with User.query.filter_by(username=username).first()
        # If user exists AND check_password_hash(user.password_hash, password):
        #   session["user_id"] = user.id
        #   return redirect(url_for("dashboard"))
        pass
    return render_template("auth.html", mode="Login")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/hatch", methods=["POST"])
def hatch():
    if "user_id" not in session:
        return redirect(url_for("login"))
    name = request.form.get("name", "").strip()
    species = request.form.get("species", "Dragon")
    if name:
        pet = Creature(name=name, species=species, user_id=session["user_id"])
        db.session.add(pet)
        db.session.commit()
    return redirect(url_for("dashboard"))


@app.route("/action/<int:creature_id>/<move>", methods=["POST"])
def action(creature_id: int, move: str):
    if "user_id" not in session:
        return redirect(url_for("login"))
    pet = db.session.get(Creature, creature_id)
    if pet and pet.user_id == session["user_id"]:
        if move == "feed":
            pet.feed()
        elif move == "rest":
            pet.rest()
        db.session.commit()
    return redirect(url_for("dashboard"))


@app.route("/leaderboard")
def leaderboard():
    # TODO 4: Query the top 10 creatures ordered by XP descending:
    # top = Creature.query.order_by(Creature.xp.desc()).limit(10).all()
    top = []
    return render_template("leaderboard.html", top_creatures=top)


if __name__ == "__main__":
    print("🗄️ Multiplayer Sanctuary on http://0.0.0.0:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)
