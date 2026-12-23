"""Selective State Space Model (SSM) layer primitives."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class SSMConfig:
    state_size: int = 16
    conv_kernel: int = 4
    expand_factor: int = 2


class SelectiveSSM:
    """Pure-Python selective recurrent state-space step."""

    def __init__(self, config: SSMConfig | None = None) -> None:
        self.config = config or SSMConfig()

    def step(self, x: list[float], state: list[float] | None = None, decay: float = 0.9) -> tuple[list[float], list[float]]:
        prev = state if state is not None else [0.0] * len(x)
        next_state = [decay * s + (1.0 - decay) * v for s, v in zip(prev, x)]
        return list(next_state), next_state
