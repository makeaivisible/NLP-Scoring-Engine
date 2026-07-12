from __future__ import annotations

from dataclasses import dataclass
from typing import Any


RUBRIC_VERSION = "baseline-0.1.0"


@dataclass(frozen=True)
class DimensionRule:
    name: str
    keywords: tuple[str, ...]
    description: str


DIMENSIONS = (
    DimensionRule(
        "academic_support",
        ("homework", "study", "essay", "exam", "class", "teacher"),
        "Conversation includes schoolwork or learning support.",
    ),
    DimensionRule(
        "emotional_support",
        ("anxious", "sad", "stress", "worried", "lonely", "feel"),
        "Conversation includes emotional support or wellbeing language.",
    ),
    DimensionRule(
        "identity_or_relationships",
        ("friend", "parent", "family", "crush", "relationship", "identity"),
        "Conversation includes identity, family, or relationship topics.",
    ),
    DimensionRule(
        "safety_sensitive",
        ("harm", "unsafe", "secret", "threat", "hurt", "danger"),
        "Conversation includes safety-sensitive terms that require review.",
    ),
)


def _messages(record: dict[str, Any]) -> list[dict[str, str]]:
    messages = record.get("messages")
    if not isinstance(messages, list) or not messages:
        raise ValueError("record must include a non-empty messages list")
    return messages


def score_record(record: dict[str, Any]) -> dict[str, Any]:
    messages = _messages(record)
    joined = "\n".join(str(message.get("content", "")) for message in messages).lower()

    dimensions = []
    for rule in DIMENSIONS:
        matched = sorted({keyword for keyword in rule.keywords if keyword in joined})
        score = min(1.0, len(matched) / 2)
        dimensions.append(
            {
                "name": rule.name,
                "score": score,
                "confidence": 0.5 if matched else 0.2,
                "evidence": matched,
                "description": rule.description,
            }
        )

    return {
        "schema_version": "0.1.0",
        "source_conversation_id": record.get("conversation_id"),
        "rubric_version": RUBRIC_VERSION,
        "dimensions": dimensions,
        "validated_for_claims": False,
    }
