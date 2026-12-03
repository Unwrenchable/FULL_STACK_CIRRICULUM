# 0 → 100 outcomes (what “full-stack” means here)

This quest takes a **day-one beginner** to a working **full-stack Python developer** who can ship a themed multiplayer web app.

“100” = you can build, test, and deploy the same engine end-to-end — not every framework on Earth.

## Skill ladder

| Score | Milestone | You can… | Evidence |
| ----- | --------- | -------- | -------- |
| 0 | Day one | Open the Hub, name a world | Hub Step: World saved |
| 15 | Feel before code | Explain hunger / energy / xp by clicking | Hub Play + block steps |
| 30 | First functions | Write `create` / `feed` / `rest` / `train` | Code Lab PASSED + `starter.py` synced |
| 40 | Terminal independence | Run `python`, `pip`, `pytest` yourself | Terminal belts 1–5 |
| 55 | OOP + persistence | Classes, team list, JSON save/load | `pytest stage_2_…` green |
| 70 | Web UI | Flask routes + HTML templates | `pytest stage_3_…` + browser UI |
| 85 | Multi-user data | Accounts, hashed passwords, SQL leaderboard | `pytest stage_4_…` green |
| **100** | Live full-stack | JSON API + `fetch()` + deploy link | `pytest stage_5_…` + live URL (see `DEPLOY.md`) |
| 110 | Bonus | Character chat (offline or LLM) | `pytest stage_6_…` green |

## Core stack you learn

- **Language:** Python 3 (dicts → functions → classes)
- **Web:** Flask, Jinja templates, forms, sessions
- **Data:** JSON files → SQLite + SQLAlchemy
- **Security basics:** password hashing (not plain text)
- **Frontend glue:** HTML + vanilla JS `fetch()` (no framework required)
- **Ship:** local LAN + Render (or similar) from `DEPLOY.md`
- **Quality:** pytest contracts on every Core Path stage

## What this path deliberately skips (for later)

Modern SPA frameworks (React/Vue), TypeScript, Docker, Kubernetes, advanced DevOps, mobile apps. After Stage 5 you have the mental model to learn those on purpose.

## How to verify yourself

```bash
python start_quest.py          # Hub adventure → graduate roadmap
python verify_curriculum.py    # Teacher/CI: solutions must stay green
pytest stage_N_.../test_stage_N.py -s
```

In the Hub graduate screen, use **Check this stage** after each folder’s pytest passes.
