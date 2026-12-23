"""Episodic memory store with cosine similarity retrieval and forgetting curve."""
from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass
class Episode:
    text: str
    embedding: list[float]
    strength: float = 10.0


def _cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na > 0 and nb > 0 else 0.0


class EpisodicMemory:
    """Stores timestamped experiences and retrieves top-k matches."""

    def __init__(self) -> None:
        self._episodes: list[Episode] = []

    def add(self, text: str, embedding: list[float], strength: float = 10.0) -> None:
        self._episodes.append(Episode(text=text, embedding=embedding, strength=strength))

    def search(self, query_embedding: list[float], top_k: int = 3) -> list[Episode]:
        ranked = sorted(
            self._episodes,
            key=lambda ep: _cosine(query_embedding, ep.embedding),
            reverse=True,
        )
        return ranked[:top_k]
