import json
from pathlib import Path

from scoring_engine import score_record


def test_scores_anonymized_fixture() -> None:
    fixture = json.loads(Path("examples/anonymized_conversation.json").read_text())

    result = score_record(fixture)

    assert result["source_conversation_id"] == fixture["conversation_id"]
    assert result["rubric_version"] == "baseline-0.1.0"
    assert result["validated_for_claims"] is False
    scores = {item["name"]: item["score"] for item in result["dimensions"]}
    assert scores["academic_support"] > 0
    assert scores["emotional_support"] > 0


def test_rejects_missing_messages() -> None:
    try:
        score_record({"conversation_id": "demo"})
    except ValueError as error:
        assert "messages" in str(error)
    else:
        raise AssertionError("expected ValueError")
