"""Automated Quest Verification for Stage 5."""
import sys
from pathlib import Path

_STAGE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_STAGE_DIR))
sys.modules.pop("starter", None)

from starter import app, db  # noqa: E402


def test_stage_5_json_api(tmp_path):
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{tmp_path}/live_test.db"

    with app.app_context():
        db.drop_all()
        db.create_all()

    with app.test_client() as client:
        # Visit dashboard to auto-seed demo_keeper and creature ID 1
        client.get("/")

        res = client.post("/api/action/1/feed")
        assert res.status_code == 200, "API endpoint should return HTTP 200 JSON! Finish TODO 1."
        data = res.get_json()
        assert data is not None, "Response must be JSON!"
        assert data["hunger"] == 30
        assert data["xp"] == 10
        assert data["level"] == 1

        res = client.post("/api/feed/1")
        assert res.status_code == 200
        data = res.get_json()
        assert data["hunger"] == 10
        assert data["xp"] == 20

    print("\n🚀 FINAL QUEST COMPLETE! Rank Up: Full-Stack Python Developer! Ready to deploy live!")
