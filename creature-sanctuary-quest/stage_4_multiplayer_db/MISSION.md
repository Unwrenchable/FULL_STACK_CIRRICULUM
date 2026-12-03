# 🗄️ Stage 4: Go Multiplayer with a Real Database!

What happens when your friends want their own accounts and compete for the #1 spot on a leaderboard? A single JSON file won't cut it anymore — it's time for **SQLite** and **SQLAlchemy**!

Same creature moves (`feed` / `rest`). New powers: private teams per keeper, hashed passwords, and a global XP leaderboard.

### 🎯 Your Quest Objectives

Open `starter.py` and complete the 4 `# TODO:` missions:

1. **Relational Models (`User` & `Creature`):** Connect `Creature` to `User` using `db.ForeignKey("user.id")` so every player owns their own private team.
2. **Secure Signup (`/register`):** Hash the player's password with `generate_password_hash()` (never store plain-text passwords!) and save the new `User` to `db.session`.
3. **Login Session (`/login`):** Verify the password with `check_password_hash()` and store `session["user_id"] = user.id`.
4. **Global Leaderboard (`/leaderboard`):** Query the top 10 highest-XP creatures across *all* players using `Creature.query.order_by(Creature.xp.desc()).limit(10).all()`.

### 🧠 Why This Matters

Stage 5 keeps this database and adds a live JSON API on top. You're building the multiplayer heart of the sanctuary.

### ▶️ How to Play & Test

```bash
python stage_4_multiplayer_db/starter.py
pytest stage_4_multiplayer_db/test_stage_4.py -s
```

Then open the preview URL, register a keeper name, hatch a creature, and check the leaderboard!

### 🏆 Rank Reward

Pass the tests, then Hub graduate → **Check this stage** to unlock Stage 5 (**Database Master** → Final Boss).
