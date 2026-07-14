"""Utility helpers for classifying a score into high, medium, or low."""


def classify_score(score: float) -> str:
    """Return a category based on the score thresholds.

    Rules:
    - score >= 70 -> "high"
    - 40 <= score < 70 -> "medium"
    - score < 40 -> "low"
    """
    if score >= 70:
        return "high"
    if score >= 40:
        return "medium"
    return "low"
