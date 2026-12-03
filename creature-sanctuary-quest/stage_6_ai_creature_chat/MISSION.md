# 🗣️ Stage 6 (Bonus): Teach Your Creatures to Talk!

You already shipped a full-stack sanctuary. This **bonus quest** gives every creature a personality — and optionally a real AI brain using a **free** LLM API.

Works offline too: without an API key, creatures still reply with species-based personality lines so Chromebooks / Codespaces stay fun.

### 🎯 Your Quest Objectives

1. **Personality Pack (`PERSONALITIES`):** Map each species to a short voice (Dragon = dramatic, Fox = clever, etc.).
2. **Offline Chat (`chat_offline`):** Build a reply using the creature's name, species personality, and the player's message — no internet required.
3. **API Chat (`chat_with_llm`):** If `GROQ_API_KEY` is set, call Groq's free Llama API; otherwise fall back to offline chat.
4. **JSON Route (`/api/chat/<id>`):** Accept `{"message": "..."}` and return `{"reply": "...", "source": "offline"|"llm"}`.
5. **Talk Button UI:** Add a tiny chat box on the live dashboard that `fetch()`es your new endpoint.

### 🔑 Free API Key (Optional)

1. Create a free account at [https://console.groq.com](https://console.groq.com)
2. Make an API key
3. In Codespaces / terminal:

```bash
# Windows PowerShell
$env:GROQ_API_KEY = "your_key_here"

# Mac / Linux / Codespaces
export GROQ_API_KEY="your_key_here"
```

Never commit your key to git! `.gitignore` already blocks `.env`.

### ▶️ How to Play & Test

```bash
python stage_6_ai_creature_chat/starter.py
pytest stage_6_ai_creature_chat/test_stage_6.py -s
```

### 🏆 Rank Reward

**Creature Whisperer** — your sanctuary can talk back!
