# 🎨 Stage 0: Invent YOUR World!

Before you write game code, you invent the **story**. The later stages teach the same coding skills either way — creatures, pizza chefs, space crews, skate teams… **you** pick.

This stage has **no Python TODOs**. Your quest is imagination + a JSON passport called `my_world.json`.

### 🧭 Two Paths (every stage from here on)

| Path | What it means |
| ---- | ------------- |
| **Core Path** | Small rules so your game can level up through Stages 1–5 (and still pass pytest). |
| **Creative Path** | Your ideas — names, vibes, secret features. Pytest will **not** punish weird creativity. |

### 🎯 Core Path Objectives

1. Copy the starter world file to the **repo root** as `my_world.json` (or edit the one already there).
2. Fill in:
   - `theme` — the name of your game world
   - `entity_word` — what you call one character (`pet`, `chef`, `pilot`, `skater`…)
   - `types` — at least **3** kinds of characters
   - `stats` labels — rename how `hunger`, `energy`, and `xp` *feel* in your world  
     (keep the keys `hunger` / `energy` / `xp` — that’s the shared game engine)
   - `actions` labels — rename Care / Rest / Train in your voice
3. Run the Stage 0 check:

```bash
pytest stage_0_invent_your_world/test_stage_0.py -s
```

### ✨ Creative Path (pick at least one)

- Write a wild `tagline` and `flavor.welcome` message
- Add a fourth or fifth type with a funny name
- Fill `creative_notes` with a secret feature you want by Stage 5 (leaderboard prize? rival AI? day/night cycle?)
- Remix from `demo_world/` (sanctuary, pizza, space, skate) — then **change it** so it’s yours

### 🧪 Demo Worlds (optional inspiration — not required!)

Browse `demo_world/` and copy one into `my_world.json` if you want a head start:

- `sanctuary.json` — classic creature caretaker
- `pizza_empire.json` — oven-heat pizza empire
- `space_crew.json` — starship crew management
- `skate_park.json` — skaters, stamina, style points

### ▶️ Next

Open `stage_1_terminal_pet/MISSION.md`. The terminal game will greet you with **your** theme and labels.
