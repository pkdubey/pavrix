"""Continuous learning without catastrophic forgetting (replay + EWC penalty)."""
from __future__ import annotations


class ReplayBuffer:
    """Bounded experience replay buffer for continual pre-training/SFT."""

    def __init__(self, capacity: int = 10_000) -> None:
        self.capacity = capacity
        self._items: list[dict] = []

    def add(self, item: dict) -> None:
        if len(self._items) >= self.capacity:
            self._items.pop(0)
        self._items.append(item)

    def sample(self, n: int) -> list[dict]:
        return self._items[-n:] if n > 0 else []


def ewc_penalty(current: list[float], anchor: list[float], fisher: list[float], lam: float = 0.4) -> float:
    """Compute Elastic Weight Consolidation (EWC) quadratic penalty."""
    return 0.5 * lam * sum(f * ((w - a) ** 2) for w, a, f in zip(current, anchor, fisher))
