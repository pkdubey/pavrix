"""PaV-70 (70B MoE, ~12B active) architecture configuration."""
from dataclasses import dataclass


@dataclass(frozen=True)
class PaV70Config:
    vocab_size: int = 128_000
    hidden_size: int = 8192
    num_layers: int = 80
    num_heads: int = 64
    num_kv_heads: int = 8
    num_experts: int = 8
    top_k: int = 2
    max_context: int = 1_048_576
    total_params_b: float = 70.0
    active_params_b: float = 12.0


def sparsity_ratio(cfg: PaV70Config | None = None) -> float:
    """Return active-to-total parameter ratio for PaV-70 MoE."""
    c = cfg or PaV70Config()
    return c.active_params_b / c.total_params_b
