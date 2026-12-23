"""Selective State Space Model (SSM) layer primitives."""
from dataclasses import dataclass


@dataclass
class SSMConfig:
    state_size: int = 16
    conv_kernel: int = 4
    expand_factor: int = 2
