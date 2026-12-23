"""Conformer encoder for Pavrix ASR (22 scheduled Indian languages + English)."""


class ConformerEncoder:
    def __init__(self, num_layers: int = 12, hidden_size: int = 256) -> None:
        self.num_layers = num_layers
        self.hidden_size = hidden_size

    def encode(self, frames: list[float]) -> list[float]:
        return list(frames)
