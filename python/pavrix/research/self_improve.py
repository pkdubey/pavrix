"""PavSelfEvolve — Self-critique & synthetic data generation without forgetting."""
from __future__ import annotations


def generate_self_training_sample(prompt: str, response: str, score: float) -> dict | None:
    """Accept high-confidence self-critiqued samples into replay buffer."""
    if score < 0.85:
        return None
    return {"prompt": prompt, "response": response, "score": score, "replay_protected": True}
