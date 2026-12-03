# Deploy Your Game (GitHub Optional)

You built it. Now show someone — in class, at home, or on the public web.

## Path 1 — No accounts (classroom / home demo) ✅ recommended first

Run your finished Stage 5 app and share the screen or the LAN URL:

```bash
python stage_5_live_fullstack/starter.py
# or the reference build:
python stage_5_live_fullstack/solution/app.py
```

- On the same computer: open `http://127.0.0.1:5000`
- On classroom Wi‑Fi: open `http://TEACHER_IP:5000` on student Chromebooks  
  (teacher finds IP with `ipconfig` on Windows or `ip addr` on Linux)

**Trophy moment:** friends play your world live. No GitHub. No cloud signup.

## Path 2 — PythonAnywhere free (browser upload, no GitHub)

1. Create a free account at [https://www.pythonanywhere.com](https://www.pythonanywhere.com)
2. **Files** → upload your project zip (from `pack_for_classroom.py`) and unpack it
3. **Web** → Add a new web app → Manual config → Flask
4. Point the WSGI file / working directory at `stage_5_live_fullstack/starter.py` (after TODOs) or `solution/app.py`
5. Set a `SECRET_KEY` in the web-app environment variables
6. Reload — share your `https://YOURNAME.pythonanywhere.com` link

Exact WSGI click-paths change over time; PythonAnywhere’s Flask help page matches their current UI. The key idea: **upload files in the browser**, no git required.

## Path 3 — Optional GitHub + Render

Only if students are allowed GitHub accounts:

1. Push the project to a GitHub repo
2. Sign into [Render.com](https://render.com) (often via GitHub)
3. **New** → **Blueprint** and use the root `render.yaml`
4. Wait for **Live**, share the `.onrender.com` URL

Free-tier apps may sleep when idle; the first visit can take ~30 seconds.

### Deploy *your* code on Render

After Stage 5 TODOs, set:

```yaml
startCommand: python stage_5_live_fullstack/starter.py
```

## Common fix-ups

| Problem | Fix |
| ------- | --- |
| Classmates can't open teacher IP | Same Wi‑Fi; allow port 5000 through OS firewall; use `0.0.0.0` bind (already in starters) |
| PythonAnywhere can't find templates | Working directory must be the stage folder that contains `templates/` |
| Want zero cloud forever | Path 1 is a complete win for the curriculum |

## You did it

Terminal → classes → website → database → live API → **shown to humans**.

GitHub was never the boss of this quest.
