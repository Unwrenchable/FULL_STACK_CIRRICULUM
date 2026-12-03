# Helper & reference (students + teachers)

Use this when the adventure’s **Hint** button isn’t enough.  
In the browser Hub, the same cards live under **🛟 Helper**.

## How to get unstuck (order)

1. Read the yellow **Goal** on the current step  
2. Press **💡 Need a hint?** (shows one clue at a time)  
3. Open **Helper** for recipes / terminal commands  
4. Read that stage’s `MISSION.md`  
5. Ask an AI coach (must follow `TUTOR_RULES.md`)  
6. Last resort: peek at `solution/` — then close it and rewrite yourself  

## The three meters

| Engine key | Means | Care/Feed | Rest | Train |
| ---------- | ----- | --------- | ---- | ----- |
| `hunger` (Need) | How empty | −20 (min 0) | +10 | +15 |
| `energy` | Readiness | — | +25 (max 100) | −20 if ≥ 20 |
| `xp` | Progress | +10 | — | +30 |

## Building-block words (plain → real term)

The Hub teaches these as you go. Missions use the same phrasing.

| Plain | Term | How missions say it |
| ----- | ---- | ------------------- |
| Meter on the character | **stat** | hunger / energy / xp |
| Labeled box | **variable** | `energy = 50` |
| Put a value in the box | **assignment** | `energy = energy - 20` |
| Backpack with pockets | **dictionary** | `pet = { ... }` |
| Pocket label | **key** | `pet["energy"]` |
| Yes/no check | **condition** | `energy >= 20` |
| Which path runs | **if / else** | if … else … |
| Named recipe of steps | **function** | `def feed_creature(pet):` |
| Ingredient you pass in | **parameter** | the `pet` in parentheses |
| Hand the result back | **return** | `return pet` |
| Robot that checks work | **pytest** | gray command in MISSION.md |

Helper drawer → **Vocabulary** card has the short list.

## Stage 1 code recipes

```python
def create_creature(name, species):
    return {"name": name, "species": species, "hunger": 50, "energy": 50, "xp": 0}

def feed_creature(pet):
    pet["hunger"] = max(0, pet["hunger"] - 20)
    pet["xp"] += 10
    return pet

def rest_creature(pet):
    pet["energy"] = min(100, pet["energy"] + 25)
    pet["hunger"] = min(100, pet["hunger"] + 10)
    return pet

def train_creature(pet):
    if pet["energy"] >= 20:
        pet["energy"] -= 20
        pet["hunger"] = min(100, pet["hunger"] + 15)
        pet["xp"] += 30
    else:
        print("too tired")
    return pet
```

## Stage 2–5 idea cards (not full answers)

| Stage | Core idea |
| ----- | --------- |
| 2 OOP | A **class** is a blueprint; `self.name` is an attribute; `to_dict`/`from_dict` round-trip JSON |
| 3 Web | A **route** maps a URL → Python function → HTML template |
| 4 DB | A **table row** is a record; hash passwords; `session["user_id"]` remembers who logged in |
| 5 API | Return `jsonify(...)` instead of a full page; JS `fetch` updates numbers without reload |

## Terminal cheat sheet

```bash
python --version
python -m pip install -r requirements.txt
python start_quest.py
python stage_1_terminal_pet/starter.py
pytest stage_1_terminal_pet/test_stage_1.py -s
```

## After the adventure (Stages 2–6)

Folders `stage_2_…` through `stage_6_…` each have:

- `MISSION.md` — Core Path + Creative Path  
- `starter.py` — your TODOs  
- `test_stage_N.py` — rank-up check  
- `solution/` — answer key (last resort)  

They unlock **one at a time**. In the Hub graduate screen, press **Check this stage** after pytest is green.

```bash
python stage_2_creature_oop/starter.py
pytest stage_2_creature_oop/test_stage_2.py -s
# then Stage 3 → 4 → 5 (100) → optional 6
```

Scoreboard: [OUTCOMES.md](OUTCOMES.md).

## Code Lab → Terminal

When **Check my code** passes in the Hub, your functions are saved into `stage_1_terminal_pet/starter.py`.  
That is the file Terminal belts and pytest use — you should not need to retype Stage 1 by hand.

## AI coach

Point any assistant at `TUTOR_RULES.md`. It should give hints and tiny *other-theme* examples — not paste finished `# TODO:` solutions.
