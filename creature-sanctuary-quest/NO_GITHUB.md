# No GitHub Needed

GitHub and Codespaces are **optional**. The whole quest runs from a folder on disk.

## Best first step (still no GitHub)

```bash
python -m pip install -r requirements.txt
python start_quest.py
```

Browser opens → invent world → playground → code lab → **then** Terminal Dojo teaches real commands.

See [LEARNING_CURVE.md](LEARNING_CURVE.md).

## Student paths (pick one)

### A) Classroom zip (best for schools)

1. Teacher runs `python pack_for_classroom.py` (or shares the ready zip).
2. Student downloads / copies `creature-sanctuary-quest-classroom.zip`.
3. Unzip → open the `creature-sanctuary-quest` folder.
4. Install Python 3.12+ if needed: [python.org/downloads](https://www.python.org/downloads/)
5. In that folder:

```bash
python -m pip install -r requirements.txt
python stage_1_terminal_pet/starter.py
```

Works on **USB sticks**, **Google Drive**, **OneDrive**, **Canvas/Schoology files**, email attachments.

### B) Single bootstrap file

A teacher can also send only `bootstrap.py`:

```bash
python bootstrap.py --out creature-sanctuary-quest --skip-install
cd creature-sanctuary-quest
python -m pip install -r requirements.txt
```

That recreates the full tree with **no git clone**.

### C) School lab image / shared network drive

Copy the unzipped folder to `H:\` or a shared class drive. Students open it in VS Code / Cursor / Notepad++ and run Python in the terminal.

## Chromebook notes (still no GitHub)

| Option | Notes |
| ------ | ----- |
| **Linux on ChromeOS** (Crostini) | Settings → Developers → Linux → then `python3` + pip in the Linux terminal |
| **School Windows lab** | Install Python once per machine; use the zip |
| **Teacher hosts Stage 3–5** | Teacher runs `python stage_3_web_portal/starter.py` on the LAN; students open the printed URL in Chrome |
| **PythonAnywhere (free)** | Upload the zip in the browser; no GitHub account required for basic use |

Codespaces is nice when GitHub *is* allowed — it is not required.

## Deploy without GitHub (Stage 5)

See `stage_5_live_fullstack/DEPLOY.md`:

1. **Show-and-tell locally / on classroom Wi‑Fi** (always works)
2. **PythonAnywhere** — upload files in the browser
3. **Optional:** GitHub + Render if the school allows accounts later

## What teachers should hand out

- `dist/creature-sanctuary-quest-classroom.zip` **or** the unzipped folder on USB
- Link/printout of this page + `CREATIVE_PATH.md`
- Reminder: invent `my_world.json` first (Stage 0)

## Optional GitHub later

Using GitHub is fine for backup or collaboration — treat it as a **mirror**, not a gate.
