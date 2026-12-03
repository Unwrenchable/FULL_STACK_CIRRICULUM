# Stage 2: Class Factory + Save File (Still YOUR World)

Stage 1 used one **dictionary** (backpack). Now you want a **team** that survives closing the terminal.

Same engine **stats** / **keys**. Your `my_world.json` still drives the menu voice.

New words this stage: **class** (blueprint for many creatures) · **method** (function that lives on the object) · **JSON** (save file spelling of your dicts).

### Core Path (must pass pytest)

1. **`Creature.__init__`:** Store `name`, `species`, `hunger`, `energy`, `xp` (same keys as Stage 1).
2. **`battle`:** Both need energy >= 25 (**condition**); both lose 25 energy and gain +40 XP; **return** True/False.
3. **`to_dict` / `from_dict`:** Turn the object into a **dict** / rebuild from a dict (for JSON).
4. **`save_sanctuary` / `load_sanctuary`:** Write/read JSON; missing file -> [] via try/except FileNotFoundError.

```bash
python stage_2_creature_oop/starter.py
pytest stage_2_creature_oop/test_stage_2.py -s
```

### Creative Path (pick at least one)

- Hatch two teammates using **your** types from `my_world.json`
- Invent what a battle/challenge means in your story (cook-off, dogfight, versus run...)
- After tests pass: jot a custom Stage 3 web button idea in `my_world.json` -> `creative_notes`

### Bridge to Stage 3

The website will show the same team — with your labels — in the browser.

When pytest is green, open the Hub graduate screen and press **Check this stage** to unlock Stage 3.
