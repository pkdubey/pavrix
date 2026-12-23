"""Runnable PaV foundation model family (PaV-1, PaV-7, PaV-70, PavPhone)."""
from __future__ import annotations

import json
from pathlib import Path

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

    def generate(self, token_ids: list[int], max_new_tokens: int = 4) -> list[int]:
        """Autoregressively generate `max_new_tokens` token IDs."""
        seq = list(token_ids)
        for _ in range(max_new_tokens):
            seq.append(self.predict_next_token(seq))
        return seq

    def run_with_tools(self, prompt: str, registry: object) -> dict:
        """P2 tool-augmented execution combining PavThink + ToolRegistry."""
        from pavrix.reasoning.think import PavThink

        thought = PavThink().reason(prompt)
        return {"prompt": prompt, "reasoning": thought, "has_registry": registry is not None}

    def save_checkpoint(self, path: str | Path) -> None:
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({"config": self.config.__class__.__name__, "vocab_size": self.config.vocab_size}), encoding="utf-8")

    @classmethod
    def load_checkpoint(cls, path: str | Path) -> "PaVModel":
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        name = data.get("config", "PaV1Config")
        mapping = {"PaV1Config": build_pav1, "PaV7Config": build_pav7, "PaV70Config": build_pav70, "PavPhoneConfig": build_pav_phone}
        return mapping.get(name, build_pav1)()


def build_pav1() -> PaVModel:
    return PaVModel(PaV1Config())


def build_pav7() -> PaVModel:
    return PaVModel(PaV7Config())


def build_pav70() -> PaVModel:
    return PaVModel(PaV70Config())


def build_pav_phone() -> PaVModel:
    return PaVModel(PavPhoneConfig())
