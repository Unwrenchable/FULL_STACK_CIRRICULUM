# Stage 1: Bring Your World to Life (Terminal)

Your Stage 0 world is the **skin** (theme). This stage builds the **engine**: **dictionaries** (backpacks), a `while` loop, **if/else** (gates), and **functions** (named recipes).

Under the hood the engine still uses **stats** with fixed **keys** `hunger` / `energy` / `xp` so later stages can upgrade the same game. On screen, players see *your* labels from `my_world.json`.

Same words you learned in the Hub: variable · dict/key · condition · function · parameter · return · pytest.

### Core Path (must pass pytest)

Open `starter.py` and complete the 4 `# TODO:` **functions**:

1. **`create_creature`:** **Return** a **dict** with keys `"name"`, `"species"`, `"hunger"` (`50`), `"energy"` (`50`), `"xp"` (`0`).
2. **`feed_creature`:** Hunger -20 (min 0), XP +10. (**parameter** `pet` is the backpack you change.)
3. **`rest_creature`:** Energy +25 (max 100), hunger +10.
4. **`train_creature`:** **If** energy >= 20 (**condition**) → energy -20, hunger +15, XP +30; **else** print a tired message (use your world voice!).

```bash
python stage_1_terminal_pet/starter.py
pytest stage_1_terminal_pet/test_stage_1.py -s
```

### Creative Path (pick at least one — not graded by pytest)

- Play the game and confirm the menu uses **your** action labels from `my_world.json`
- Invent a funny too-tired message that fits your theme
- Add a fifth menu idea in comments (code extras in later stages)
- Swap `my_world.json` for a `demo_world/` pack, then rename it so it is obviously yours

### Why the engine keys stay fixed

Think of `hunger` as need, `energy` as go-power, `xp` as progress. You rename the feel; the code highway stays open for Stages 2-5.
