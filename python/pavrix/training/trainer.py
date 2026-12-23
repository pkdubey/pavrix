"""Core training loop for PaV-1/7/70."""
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
