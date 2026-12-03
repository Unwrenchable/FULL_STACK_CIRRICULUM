"""Automated Quest Verification for Stage 3."""
import sys
from pathlib import Path

_STAGE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_STAGE_DIR))
sys.modules.pop("starter", None)

from starter import app  # noqa: E402


def test_stage_3_flask_routes(tmp_path):
    app.config["TESTING"] = True
    app.config["SAVE_FILE"] = tmp_path / "web_save.json"

    with app.test_client() as client:
        res = client.get("/")
        assert res.status_code == 200
        assert b"Sparky" in res.data, "Home page should show the default creature Sparky!"
        assert b"TODO 1" not in res.data, "Finish TODO 1 — return render_template(...)."

        res = client.post("/hatch", data={"name": "Zuzu", "species": "Fox"}, follow_redirects=True)
        assert res.status_code == 200
        assert b"Zuzu" in res.data, "After hatching, Zuzu should appear on the page!"

        res = client.post("/action/1/feed", follow_redirects=True)
        assert res.status_code == 200
        assert b"30/100" in res.data, "Feeding Zuzu should drop hunger from 50 to 30!"

    print("\n🌐 QUEST COMPLETE! Rank Up: Web Portal Wizard! Ready for Stage 4 (Multiplayer DB)!")
