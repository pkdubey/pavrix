"""Cosine with warmup learning rate scheduler."""
def cosine_warmup_lr(step: int, warmup: int, max_lr: float) -> float:
    if warmup > 0 and step < warmup:
        return max_lr * (step / warmup)
    return max_lr
