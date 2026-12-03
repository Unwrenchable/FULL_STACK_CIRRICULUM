"""Automated Quest Verification for Stage 4."""
import sys
from pathlib import Path

_STAGE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_STAGE_DIR))
sys.modules.pop("starter", None)

from starter import app, db  # noqa: E402


def test_stage_4_auth_and_leaderboard(tmp_path):
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{tmp_path}/test.db"

    with app.app_context():
        db.drop_all()
        db.create_all()

    with app.test_client() as client:
        res = client.post(
            "/register",
            data={"username": "ash", "password": "pikachu123"},
            follow_redirects=True,
        )
        assert res.status_code == 200
        assert b"ash&#39;s Sanctuary" in res.data or b"ash's Sanctuary" in res.data, (
            "Register should log you in and show your sanctuary dashboard!"
        )

        client.post("/hatch", data={"name": "Charizard", "species": "Dragon"}, follow_redirects=True)
        res = client.get("/leaderboard")
        assert b"Charizard" in res.data, "Leaderboard should list Charizard (finish TODO 4)!"
        assert b"ash" in res.data, "Leaderboard should show the keeper name!"

    print("\n🗄️ QUEST COMPLETE! Rank Up: Database Master! Ready for Stage 5 (Live Full-Stack)!")
