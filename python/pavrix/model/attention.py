"""Grouped-Query Attention (GQA) with sliding window and attention sinks."""
from dataclasses import dataclass


@dataclass
class AttentionConfig:
    num_heads: int = 16
    num_kv_heads: int = 4
    sliding_window: int = 4096
    num_sink_tokens: int = 4
