"""PavSelfEvolve — Self-critique & synthetic data generation without forgetting."""
from __future__ import annotations

from pavrix.research.continuous_learning import ReplayBuffer


def generate_self_training_sample(prompt: str, response: str, score: float) -> dict | None:
    """Accept high-confidence self-critiqued samples into replay buffer."""
    if score < 0.85:
        return None
    return {"prompt": prompt, "response": response, "score": score, "replay_protected": True}


class SelfImprovementLoop:
    """Phase 6 continuous self-improvement coordinator backed by ReplayBuffer."""

    def __init__(self, capacity: int = 10_000) -> None:
        self.buffer = ReplayBuffer(capacity=capacity)

    def run_cycle(self, prompt: str, response: str, score: float) -> bool:
        sample = generate_self_training_sample(prompt, response, score)
        if sample is None:
            return False
        self.buffer.add(sample)
        return True
