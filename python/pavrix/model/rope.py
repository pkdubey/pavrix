"""Rotary Position Embedding (RoPE) utilities."""

def rope_theta(extended: bool = False) -> float:
    """Return base frequency for native 128K or extended 1M context."""
    return 1_000_000.0 if extended else 500_000.0
