"""Rotary Position Embedding (RoPE) utilities."""
from __future__ import annotations

import math


def rope_theta(extended: bool = False) -> float:
    """Return base frequency for native 128K or extended 1M context."""
    return 1_000_000.0 if extended else 500_000.0


def apply_rope(vec: list[float], position: int, extended: bool = False) -> list[float]:
    """Apply pairwise 2D rotary position embedding to an even-length vector."""
    theta = rope_theta(extended=extended)
    out = list(vec)
    dim = len(vec)
    for i in range(0, dim - 1, 2):
        freq = position / (theta ** (i / max(1, dim)))
        c, s = math.cos(freq), math.sin(freq)
        x0, x1 = vec[i], vec[i + 1]
        out[i] = x0 * c - x1 * s
        out[i + 1] = x0 * s + x1 * c
    return out
