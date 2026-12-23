"""Grouped-Query Attention (GQA) with sliding window and attention sinks."""
from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass
class AttentionConfig:
    num_heads: int = 16
    num_kv_heads: int = 4
    sliding_window: int = 4096
    num_sink_tokens: int = 4


class GroupedQueryAttention:
    """Lightweight GQA + attention-sink scorer."""

    def __init__(self, config: AttentionConfig | None = None) -> None:
        self.config = config or AttentionConfig()

    def attend(self, query: list[float], keys: list[list[float]], values: list[list[float]]) -> list[float]:
        if not keys or not values:
            return list(query)
        scale = 1.0 / math.sqrt(max(1, len(query)))
        logits = [sum(q * k for q, k in zip(query, key)) * scale for key in keys]
        max_l = max(logits)
        exps = [math.exp(l - max_l) for l in logits]
        denom = sum(exps) or 1.0
        weights = [e / denom for e in exps]
        dim = len(values[0])
        return [sum(w * val[i] for w, val in zip(weights, values)) for i in range(dim)]
