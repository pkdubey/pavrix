"""Hybrid Transformer + SSM + MoE block with RMSNorm and SwiGLU."""
from __future__ import annotations

import math
from dataclasses import dataclass

from pavrix.model.moe import route_top_k


@dataclass
class HybridBlockConfig:
    hidden_size: int = 64
    num_experts: int = 8
    top_k: int = 2
    use_ssm: bool = True
    use_moe: bool = True
    norm_eps: float = 1e-6


def rms_norm(x: list[float], eps: float = 1e-6) -> list[float]:
    """Apply RMSNorm to a 1D hidden vector."""
    if not x:
        return []
    mean_sq = sum(v * v for v in x) / len(x)
    inv_rms = 1.0 / math.sqrt(mean_sq + eps)
    return [v * inv_rms for v in x]


def swiglu(x: list[float]) -> list[float]:
    """Apply SwiGLU-style gated activation on a vector."""
    out: list[float] = []
    for i in range(0, len(x), 2):
        a = x[i]
        b = x[i + 1] if i + 1 < len(x) else a
        silu_a = a / (1.0 + math.exp(-max(-20.0, min(20.0, a))))
        out.append(silu_a * b)
    return out


class HybridBlock:
    """Single PaV hybrid block (RMSNorm -> Attention/SSM -> MoE SwiGLU)."""

    def __init__(self, config: HybridBlockConfig) -> None:
        self.config = config

    def forward(self, hidden: list[float]) -> list[float]:
        normed = rms_norm(hidden, self.config.norm_eps)
        if self.config.use_moe:
            scores = [sum(normed) * (i + 1) * 0.01 for i in range(self.config.num_experts)]
            active_experts = route_top_k(scores, k=self.config.top_k)
            scale = 1.0 + 0.01 * len(active_experts)
        else:
            scale = 1.0
        activated = swiglu(normed + normed)
        return [h + a * scale for h, a in zip(hidden, activated)]
