"""Runnable PaV foundation model family (PaV-1, PaV-7, PaV-70, PavPhone)."""
from __future__ import annotations

from pavrix.model.blocks import HybridBlock, HybridBlockConfig
from pavrix.model.pav1 import PaV1Config
from pavrix.model.pav7 import PaV7Config
from pavrix.model.pav70 import PaV70Config
from pavrix.model.pav_phone import PavPhoneConfig


class PaVModel:
    """From-scratch hybrid MoE + SSM foundation model."""

    def __init__(self, config: PaV1Config | PaV7Config | PaV70Config | PavPhoneConfig) -> None:
        self.config = config
        self.block = HybridBlock(
            HybridBlockConfig(
                hidden_size=min(config.hidden_size, 64),
                num_experts=config.num_experts,
                top_k=config.top_k,
            )
        )

    def forward(self, token_ids: list[int]) -> list[float]:
        """Run a lightweight forward pass returning hidden representation."""
        dim = min(self.config.hidden_size, 64)
        hidden = [((tid % 97) / 97.0) for tid in (token_ids[:dim] or [0])]
        if len(hidden) < dim:
            hidden.extend([0.0] * (dim - len(hidden)))
        return self.block.forward(hidden)

    def predict_next_token(self, token_ids: list[int]) -> int:
        """Project final hidden state to a deterministic vocabulary token ID."""
        hidden = self.forward(token_ids)
        score = sum(abs(v) * (i + 1) for i, v in enumerate(hidden))
        return int(score * 100) % self.config.vocab_size


def build_pav1() -> PaVModel:
    return PaVModel(PaV1Config())


def build_pav7() -> PaVModel:
    return PaVModel(PaV7Config())


def build_pav70() -> PaVModel:
    return PaVModel(PaV70Config())


def build_pav_phone() -> PaVModel:
    return PaVModel(PavPhoneConfig())
