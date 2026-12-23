"""PaV-1 (1B) architecture configuration."""
from dataclasses import dataclass


@dataclass(frozen=True)
class PaV1Config:
    vocab_size: int = 128_000
    hidden_size: int = 2048
    num_layers: int = 24
    num_heads: int = 16
    num_kv_heads: int = 4
    num_experts: int = 8
    top_k: int = 2
    max_context: int = 131_072
