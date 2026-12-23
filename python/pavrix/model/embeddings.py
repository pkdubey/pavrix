"""Unified multi-modal token embeddings."""
from dataclasses import dataclass


@dataclass
class EmbeddingConfig:
    vocab_size: int = 128_000
    hidden_size: int = 2048
