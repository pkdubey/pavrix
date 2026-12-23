"""Streaming sequence data loader."""
class StreamingDataLoader:
    def __init__(self, batch_size: int = 32) -> None:
        self.batch_size = batch_size
