"""Adaptive layer-wise AdamW optimizer."""
from dataclasses import dataclass


@dataclass
class AdaptiveAdamWConfig:
    lr: float = 3e-4
    weight_decay: float = 0.1
    betas: tuple[float, float] = (0.9, 0.95)
