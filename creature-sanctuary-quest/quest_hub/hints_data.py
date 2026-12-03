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
        "Press Care, Rest, and Train once each. Watch meters AND the block/Python pane on the right.",
        "If Train says too tired, press Rest first, then Train again.",
        "When the green button unlocks, you felt the rules — continue.",
    ],
    "blocks_var": [
        "The purple box is a variable: a labeled number. Watch it change when you answer right.",
        "Energy starts at 50. Train removes 20. Ask: 50 − 20 = ?",
        "The correct tap is 30. The Python pane should show energy = energy - 20 → 30.",
    ],
    "blocks_bag": [
        "Tap pockets on the backpack. Only one pocket is energy.",
        "The Python pane shows pet[\"…\"] for the pocket you open.",
        "Tap the energy pocket, then Next.",
    ],
    "blocks_if": [
        "Drag the energy slider — bright blocks = the branch that would run.",
        "Train needs energy ≥ 20. At energy 10 the else branch lights up.",
        "Answer is No. Then continue to build the Care stack.",
    ],
    "blocks_build": [
        "Tap hunger −20, then xp +10. Skip “delete the pet”.",
        "Watch the Live Python preview write the same lines as your stack.",
        "If you mess up, hit Reset and try again.",
    ],
    "blocks_python": [
        "Hover a Scratch block — the matching Python line lights up.",
        "pet[\"hunger\"] means: open the hunger pocket in backpack pet.",
        "You do not type yet — just see that blocks and Python are the same idea.",
    ],
    "code_lab": [
        "Pick a recipe card on the left — blocks + Python appear. Use Insert recipe if you want a head start.",
        "create returns a dict with name, species, hunger 50, energy 50, xp 0.",
        "feed / rest / train match the stacks you already built. Check my code when ready.",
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
        "id": "vocab",
        "title": "Vocabulary (plain → real term)",
        "body": "stat = meter (hunger/energy/xp)\n"
        "variable = labeled box (energy = 50)\n"
        "dictionary / dict = backpack  pet[\"energy\"]\n"
        "key = pocket name\n"
        "condition = yes/no check (energy >= 20)\n"
        "if / else = gate / branch\n"
        "function = named recipe (def feed_creature…)\n"
        "parameter = ingredient you pass in (pet)\n"
        "return = hand the result back\n"
        "pytest = robot check in MISSION.md\n"
        "MISSION.md says Core Path with these same words.",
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
    "welcome": "Goal: Know the three meters (stats), then press the green button.",
    "world": "Goal: Pick a pack (or Blank), name your world (theme), press Save world.",
    "play": "Goal: Run each action (Care / Rest / Train) once — watch blocks + Python.",
    "blocks_var": "Goal: A variable is a labeled box — solve 50 − 20.",
    "blocks_bag": "Goal: A dictionary is a backpack — open the energy key/pocket.",
    "blocks_if": "Goal: An if is a gate — does Train run when energy is 10?",
    "blocks_build": "Goal: Sequence the Care statements: hunger −20, then xp +10.",
    "blocks_python": "Goal: Match block phrasing to Python syntax, then continue.",
    "code_lab": "Goal: Complete four functions (recipes), then Check my code.",
    "terminal": "Goal: Earn CLI belts 1→5 — same commands you'll see in MISSION.md.",
    "graduate": "Goal: Clear Stages 2→5 (Stage 6 optional). pytest green → Check this stage.",
}

# Words unlock as you reach each step. plain → term → how missions phrase it.
VOCAB_BY_STEP: dict[str, list[dict[str, str]]] = {
    "welcome": [
        {
            "id": "stat",
            "plain": "meter on the character",
            "term": "stat",
            "say": "hunger / energy / xp",
            "means": "A number the game tracks. Your world may rename the label; the engine key stays the same.",
        },
        {
            "id": "engine_key",
            "plain": "secret highway name",
            "term": "engine key",
            "say": '"hunger", "energy", "xp"',
            "means": "The fixed dictionary keys later stages upgrade. Themes change the feel, not these keys.",
        },
    ],
    "world": [
        {
            "id": "theme",
            "plain": "your story setting",
            "term": "theme / world",
            "say": "my_world.json → theme",
            "means": "The skin of the game: pizza, space, skate… Labels on buttons come from here.",
        },
        {
            "id": "entity",
            "plain": "what one hero is called",
            "term": "entity_word",
            "say": "chef / pilot / skater / pet",
            "means": "Singular name for one character in your world.",
        },
    ],
    "play": [
        {
            "id": "action",
            "plain": "button that changes meters",
            "term": "action / function call",
            "say": "Care → feed_creature · Rest → rest_creature · Train → train_creature",
            "means": "Something the player does. Later you write a function for each action.",
        },
        {
            "id": "block",
            "plain": "colored puzzle piece",
            "term": "block",
            "say": "change hunger by −20",
            "means": "Scratch-style step. Each block will become one Python line.",
        },
    ],
    "blocks_var": [
        {
            "id": "variable",
            "plain": "labeled box for a number",
            "term": "variable",
            "say": "energy = 50",
            "means": "A name that holds a value you can change later.",
        },
        {
            "id": "assign",
            "plain": "put a value in the box",
            "term": "assignment",
            "say": "energy = energy - 20",
            "means": "The = sign means “store this,” not “equals forever.”",
        },
    ],
    "blocks_bag": [
        {
            "id": "dict",
            "plain": "backpack with pockets",
            "term": "dictionary (dict)",
            "say": 'pet = { "energy": 50, ... }',
            "means": "One object holding many named values (keys).",
        },
        {
            "id": "key",
            "plain": "pocket label",
            "term": "key",
            "say": 'pet["energy"]',
            "means": "The string name of a pocket. Quotes matter.",
        },
    ],
    "blocks_if": [
        {
            "id": "condition",
            "plain": "yes/no check",
            "term": "condition",
            "say": "energy >= 20",
            "means": "A test that is True or False before the next lines run.",
        },
        {
            "id": "branch",
            "plain": "which path lights up",
            "term": "if / else branch",
            "say": "if …: … else: …",
            "means": "Only one side runs. Missions say “if energy is enough… else print tired.”",
        },
    ],
    "blocks_build": [
        {
            "id": "sequence",
            "plain": "order of steps",
            "term": "sequence / statements",
            "say": "first line, then next line",
            "means": "Python runs top to bottom. Order in the stack = order in the function.",
        },
        {
            "id": "expression",
            "plain": "math that makes a new number",
            "term": "expression",
            "say": "max(0, pet[\"hunger\"] - 20)",
            "means": "A value computed from other values. max/min keep numbers in range.",
        },
    ],
    "blocks_python": [
        {
            "id": "syntax",
            "plain": "computer spelling",
            "term": "syntax",
            "say": 'pet["hunger"] = …',
            "means": "Exact punctuation Python needs. Same idea as the block, stricter spelling.",
        },
        {
            "id": "indent",
            "plain": "spaces that nest under if",
            "term": "indentation",
            "say": "4 spaces under if / else / def",
            "means": "Nesting shows which lines belong inside the gate or function.",
        },
    ],
    "code_lab": [
        {
            "id": "function",
            "plain": "named recipe of steps",
            "term": "function",
            "say": "def feed_creature(pet):",
            "means": "A reusable stack of statements. Missions say “complete the TODO in this function.”",
        },
        {
            "id": "parameter",
            "plain": "ingredient you hand in",
            "term": "parameter / argument",
            "say": "def feed_creature(pet):  →  feed_creature(my_pet)",
            "means": "pet is the backpack you pass in so the function can change it.",
        },
        {
            "id": "return",
            "plain": "hand the backpack back",
            "term": "return",
            "say": "return pet",
            "means": "Send the result out of the function for the next step to use.",
        },
    ],
    "terminal": [
        {
            "id": "cli",
            "plain": "text window for commands",
            "term": "terminal / CLI",
            "say": "PowerShell · Terminal · python …",
            "means": "Where you type commands. MISSION.md shows these in gray code boxes.",
        },
        {
            "id": "pytest",
            "plain": "robot that checks your work",
            "term": "pytest",
            "say": "pytest stage_1_…/test_stage_1.py -s",
            "means": "Automated tests. Green = Core Path done. Same phrasing in every stage mission.",
        },
    ],
    "graduate": [
        {
            "id": "mission",
            "plain": "stage instruction sheet",
            "term": "MISSION.md",
            "say": "Core Path · Creative Path · Why…",
            "means": "Read this first every stage. Same vocabulary: functions, dict keys, pytest.",
        },
        {
            "id": "starter",
            "plain": "your editable homework file",
            "term": "starter.py",
            "say": "# TODO: …",
            "means": "Fill the TODOs. solution/ is last resort — rewrite yourself after peeking.",
        },
    ],
}
