"""Python-side memory operations for PavMem (forgetting curve + persistence helpers)."""
from __future__ import annotations

import math

from pavrix.memory.episodic import EpisodicMemory
from pavrix.memory.procedural import ProceduralMemory
from pavrix.memory.semantic import SemanticMemory


def retention_score(strength: float, elapsed_days: float) -> float:
    """Ebbinghaus-inspired memory retention score."""
    return math.exp(-elapsed_days / max(0.01, strength))


__all__ = ["EpisodicMemory", "SemanticMemory", "ProceduralMemory", "retention_score"]
