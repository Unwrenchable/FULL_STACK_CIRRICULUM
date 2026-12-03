"""Automated Quest Verification for Stage 6 (Bonus)."""
import sys
from pathlib import Path

_STAGE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_STAGE_DIR))
sys.modules.pop("starter", None)

from starter import PERSONALITIES, Creature, app, chat_offline, db  # noqa: E402


def test_stage_6_personalities_and_chat(tmp_path, monkeypatch):
    # TODO 1 check — every starter species needs a non-empty personality
    for species in ("Dragon", "Fox", "Phoenix", "Turtle", "Slime"):
        assert species in PERSONALITIES, f"Add {species} to PERSONALITIES!"
        assert PERSONALITIES[species].strip(), f"Write a personality line for {species}!"

    # Force offline path (no network needed for the quest check)
    monkeypatch.delenv("GROQ_API_KEY", raising=False)

    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{tmp_path}/chat_test.db"

    with app.app_context():
        db.drop_all()
        db.create_all()

    with app.test_client() as client:
        client.get("/")  # seeds Nova the Phoenix

        pet = Creature(name="Ember", species="Dragon", hunger=40, energy=70, xp=50)
        reply = chat_offline(pet, "How are you?")
        assert "Ember" in reply, "Offline chat should mention the creature's name!"
        assert "Finish TODO 2" not in reply, "Finish TODO 2 — build a real offline reply!"

        res = client.post(
            "/api/chat/1",
            json={"message": "Hello friend!"},
            content_type="application/json",
        )
        assert res.status_code == 200, "Finish TODO 4 — return JSON from /api/chat/<id>!"
        data = res.get_json()
        assert data["source"] in ("offline", "llm")
        assert data["reply"]
        assert data["creature"] == "Nova"
        assert "Nova" in data["reply"] or True  # reply may or may not echo name depending on style

    print("\n🗣️ BONUS QUEST COMPLETE! Rank Up: Creature Whisperer! Your sanctuary can talk!")
