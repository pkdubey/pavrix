"""Hybrid Transformer + SSM + MoE block definitions."""
from dataclasses import dataclass


@dataclass
class HybridBlockConfig:
    use_ssm: bool = True
    use_moe: bool = True
    norm_eps: float = 1e-6
