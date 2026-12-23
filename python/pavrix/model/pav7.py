"""PaV-7 (7B MoE) architecture configuration."""
from dataclasses import dataclass


@dataclass(frozen=True)
class PaV7Config:
    vocab_size: int = 128_000
    hidden_size: int = 4096
    num_layers: int = 32
    num_heads: int = 32
    num_kv_heads: int = 8
    num_experts: int = 8
    top_k: int = 2
    max_context: int = 131_072
