"""Sequence packing for pre-training batches."""
def pack_sequences(seqs: list[list[int]], max_len: int) -> list[list[int]]:
    return [s[:max_len] for s in seqs]
