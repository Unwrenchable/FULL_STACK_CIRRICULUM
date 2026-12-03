# 🚀 Stage 5: Live JSON API & Launch to the Internet!

Notice how in Stage 4, clicking **Feed** caused the entire browser page to flash and reload? Modern full-stack apps send tiny background JSON messages instead!

This is the final boss: a Python JSON API + vanilla JavaScript `fetch()` + free cloud deploy.

### 🎯 Your Quest Objectives

Open `starter.py` and `templates/live_dashboard.html` and complete the final missions:

1. **JSON API Endpoint (`/api/action/<int:creature_id>/<move>`):** Instead of `redirect()`, call `feed`/`rest`, commit, and return `jsonify(pet.to_json())`.
2. **Vanilla JS `fetch()` (`templates/live_dashboard.html`):** Send a `POST` request when a button is clicked and update the HTML numbers live — **no page reload**!
3. **Ship to the Real Web:** Follow `DEPLOY.md` to push your repo and launch on [Render.com](https://render.com) (free tier). Share your live `https://` link with friends and family!

### 🧠 Why This Matters

You started with a dictionary in a terminal. Now you have:

- Objects + save files  
- A web UI  
- Multiplayer accounts + SQL  
- A live API + cloud URL  

That is a **real full-stack Python project**.

### ▶️ How to Play & Test

```bash
python stage_5_live_fullstack/starter.py
pytest stage_5_live_fullstack/test_stage_5.py -s
```

Click Feed/Rest — the numbers should update instantly without the page flashing white.

### 🏆 Rank Reward

Pass the tests + ship a URL from `DEPLOY.md` = **100 / Full-Stack Python Developer**.  
(Optional Stage 6 is bonus AI chat — nice, not required for 100.)
