"""Core training loop for PaV-1/7/70."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class TrainerConfig:
    learning_rate: float = 3e-4
    precision: str = "bf16"
    max_steps: int = 100_000


class PaVTrainer:
    """Orchestrates from-scratch pre-training and SFT."""

    def __init__(self, config: TrainerConfig) -> None:
        self.config = config
        self.step_count: int = 0

    def train_step(self, batch: list[list[int]]) -> dict:
        self.step_count += 1
        return {
            "step": self.step_count,
            "batch_size": len(batch),
            "lr": self.config.learning_rate,
            "precision": self.config.precision,
        }

    def train_epoch(self, batches: list[list[list[int]]]) -> list[dict]:
        return [self.train_step(b) for b in batches]
