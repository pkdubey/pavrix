"""Explicit uncertainty & confidence estimation."""
def estimate_confidence(scores: list[float]) -> float:
    return sum(scores) / len(scores) if scores else 0.0
