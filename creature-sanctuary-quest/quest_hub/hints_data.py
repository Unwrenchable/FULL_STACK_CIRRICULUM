"""Kid-friendly hints + reference cards for the one-page adventure."""

# Progressive hints per step (show one at a time)
STEP_HINTS: dict[str, list[str]] = {
    "welcome": [
        "You are not coding yet. Just learn the three meters: Need, Energy, XP.",
        "Need = how empty they feel. Energy = how ready they are. XP = progress points.",
        "Click the green button when those three words make sense.",
    ],
    "world": [
        "Tap one big pack card (pizza, space, skate…) OR Blank.",
        "Type a World name you like. Character word = what one hero is called (chef, pilot…).",
        "Then press Save world. Nothing breaks if you rename later.",
    ],
    "play": [
        "Press Care, Rest, and Train at least once each (watch the bars).",
        "If Train says too tired, press Rest first, then Train again.",
        "When the green button unlocks, you felt the rules — continue.",
    ],
    "blocks_var": [
        "A variable is a labeled box that holds a number.",
        "Energy starts at 50. Train removes 20. Ask: 50 − 20 = ?",
        "The correct tap is 30. Then Next unlocks.",
    ],
    "blocks_bag": [
        "A dictionary is a backpack with labeled pockets (name, hunger, energy, xp).",
        "To change only energy, open the energy pocket — not name or xp.",
        "Tap the energy answer, then Next.",
    ],
    "blocks_if": [
        "if means: only do the next blocks when the check is true.",
        "Train needs energy ≥ 20. If energy is 10, the check fails.",
        "Answer is No. Then continue to build the Care stack.",
    ],
    "blocks_build": [
        "Care/Feed should: lower hunger, then raise xp. Order matters.",
        "Tap: change hunger by −20, then change xp by +10. Skip “delete the pet”.",
        "If you mess up, hit Reset stack and try again.",
    ],
    "blocks_python": [
        "pet[\"hunger\"] means: open the hunger pocket in the backpack named pet.",
        "max(0, …) means: never go below zero.",
        "You do not type yet — just notice the block stack matches the Python lines.",
    ],
    "code_lab": [
        "Fill create_creature first: return { \"name\": name, \"species\": species, \"hunger\": 50, \"energy\": 50, \"xp\": 0 }",
        "feed: pet[\"hunger\"] = max(0, pet[\"hunger\"] - 20) and pet[\"xp\"] += 10",
        "rest uses min(100, energy+25). train needs if pet[\"energy\"] >= 20: … Open Helper → Code recipes for the full shape.",
    ],
    "terminal": [
        "A terminal is a text window. Do belts in order — later belts stay locked on purpose.",
        "Belt 2: type python --version (or use Auto-detect). Belt 3 installs tools once.",
        "Belts 4–5 run your game file and pytest. Copy the gray command boxes exactly.",
    ],
    "graduate": [
        "Stages unlock one at a time. Start with Stage 2 (classes + JSON save).",
        "Pattern forever: read MISSION.md → edit starter.py → pytest → press Check this stage.",
        "Stage 5 = full-stack (API + fetch + deploy). Stage 6 is bonus AI. See OUTCOMES.md for the 0→100 map.",
    ],
}

# Always-on reference cards in the Helper drawer
REFERENCE_CARDS: list[dict] = [
    {
        "id": "meters",
        "title": "The three meters",
        "body": "Need/hunger = empty feeling (lower is better).\nEnergy = readiness (Train spends it).\nXP = progress (Care +10, Train +30).",
    },
    {
        "id": "variable",
        "title": "Variable (box)",
        "body": "A named box holding a value.\nScratch: set energy to 50\nPython: energy = 50",
    },
    {
        "id": "dict",
        "title": "Dictionary (backpack)",
        "body": "Many labeled pockets in one bag.\nPython: pet[\"energy\"] = 50\nRead a pocket: pet[\"energy\"]",
    },
    {
        "id": "if",
        "title": "If / else (gate)",
        "body": "Only run blocks when a check is true.\nif energy >= 20: train\nelse: say too tired",
    },
    {
        "id": "recipes",
        "title": "Code recipes (Stage 1)",
        "body": "create → dict with name, species, hunger 50, energy 50, xp 0\n"
        "feed → hunger max(0, hunger-20); xp += 10\n"
        "rest → energy min(100, energy+25); hunger += 10\n"
        "train → if energy >= 20: energy -= 20; hunger += 15; xp += 30",
    },
    {
        "id": "terminal",
        "title": "Terminal cheat sheet",
        "body": "python --version\n"
        "python -m pip install -r requirements.txt\n"
        "python start_quest.py\n"
        "python stage_1_terminal_pet/starter.py\n"
        "pytest stage_1_terminal_pet/test_stage_1.py -s",
    },
    {
        "id": "stages26",
        "title": "Stages 2–6 commands",
        "body": "2 OOP:  python stage_2_creature_oop/starter.py\n"
        "       pytest stage_2_creature_oop/test_stage_2.py -s\n"
        "3 Web:  python stage_3_web_portal/starter.py\n"
        "4 DB:   python stage_4_multiplayer_db/starter.py\n"
        "5 API:  python stage_5_live_fullstack/starter.py  (+ DEPLOY.md)\n"
        "6 AI:   python stage_6_ai_creature_chat/starter.py",
    },
    {
        "id": "ai",
        "title": "Ask an AI coach",
        "body": "Paste your error + say which step you're on.\n"
        "Coach must follow TUTOR_RULES.md: hints + tiny other-theme examples, not full TODO answers.\n"
        "Also read HELPER.md in the project folder.",
    },
]

STEP_GOALS: dict[str, str] = {
    "welcome": "Goal: Know the three meters, then press the green button.",
    "world": "Goal: Pick a pack (or Blank), name your world, press Save world.",
    "play": "Goal: Press Care, Rest, and Train once each, then continue.",
    "blocks_var": "Goal: Answer the quiz correctly (50 − 20).",
    "blocks_bag": "Goal: Choose the energy pocket.",
    "blocks_if": "Goal: Decide if Train works at energy 10.",
    "blocks_build": "Goal: Stack hunger −20, then xp +10 (no delete).",
    "blocks_python": "Goal: Read the Python translation, then continue.",
    "code_lab": "Goal: Fill the four functions, press Check my code until it passes.",
    "terminal": "Goal: Earn belts 1→5 in order using the gray commands.",
    "graduate": "Goal: Clear Stages 2→5 in order (Stage 6 optional). Use Check this stage after pytest.",
}
