"""Unified multi-modal token embeddings with modality markers."""
from __future__ import annotations

from dataclasses import dataclass

from pavrix.tokenizer import SPECIAL_TOKENS


@dataclass
class EmbeddingConfig:
    vocab_size: int = 128_000
    hidden_size: int = 2048


class UnifiedEmbedder:
    """Embeds text, image, audio, and code token IDs into a shared space."""

    def __init__(self, config: EmbeddingConfig | None = None) -> None:
        self.config = config or EmbeddingConfig()
        self.modality_ids = dict(SPECIAL_TOKENS)

    def embed(self, token_ids: list[int], dim: int = 16) -> list[list[float]]:
        return [[((tid + d) % 97) / 97.0 for d in range(dim)] for tid in token_ids]
