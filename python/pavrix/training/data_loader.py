"""Streaming sequence data loader."""
from __future__ import annotations

from collections.abc import Iterator


class StreamingDataLoader:
    def __init__(self, batch_size: int = 32) -> None:
        self.batch_size = batch_size

    def iter_batches(self, sequences: list[list[int]]) -> Iterator[list[list[int]]]:
        for i in range(0, len(sequences), self.batch_size):
            yield sequences[i : i + self.batch_size]
