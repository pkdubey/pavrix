"""Mixture-of-Experts (MoE) top-2 routing primitives."""

def route_top_k(scores: list[float], k: int = 2) -> list[int]:
    """Return indices of the top-k experts by score."""
    return [idx for idx, _ in sorted(enumerate(scores), key=lambda x: x[1], reverse=True)[:k]]
