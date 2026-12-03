# 🌐 Stage 3: Build Your Web Portal!

Your creatures are tired of living in a black-and-white terminal! In this stage, you will turn your game into a real website using **Flask** (a Python web framework) and **Pico.css** (which makes HTML look awesome automatically).

Same creature rules as Stages 1–2 (`feed`, `rest`, hunger/energy/xp). New superpower: play in Chrome, Edge, or on a phone.

### 🎯 Your Quest Objectives

Open `starter.py` and `templates/index.html` and complete the 4 `# TODO:` missions:

1. **Home Route (`/`):** Load the creatures and pass them into `render_template("index.html", creatures=team)`.
2. **Hatch Route (`/hatch`):** Read `name` and `species` from `request.form`, create a new `Creature`, save the updated list, and redirect back to `"/"`.
3. **Action Route (`/action/<int:index>/<move>`):** Find the creature at `index`, call `.feed()` or `.rest()` depending on `move`, save the file, and redirect back to `"/"`.
4. **Template Loop (`templates/index.html`):** Use a Jinja2 `{% for pet in creatures %}` loop to display every creature's name, level, stats, and action buttons!

### 🧠 Why This Matters

You're wrapping Stage 2's brain in a browser face. Stage 4 will swap the JSON file for a database. Stage 5 will stop full-page reloads with a JSON API. This portal is the bridge.

### ▶️ How to Play & Test

Start the web server (Codespaces will automatically pop up a browser preview!):

```bash
python stage_3_web_portal/starter.py
```

Run your quest check:

```bash
pytest stage_3_web_portal/test_stage_3.py -s
```

### 🏆 Rank Reward

Pass the tests, then Hub graduate → **Check this stage** to unlock Stage 4 (**Web Portal Wizard**).
