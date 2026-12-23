"""PavPhone — Distilled 1B mobile profile sharing PaV-1 architecture DNA."""
from dataclasses import dataclass

from pavrix.model.pav1 import PaV1Config


@dataclass(frozen=True)
class PavPhoneConfig(PaV1Config):
    """Edge/smartphone profile targeting <=4GB RAM via INT4 quantization."""

    quantization: str = "int4"
    max_ram_gb: int = 4
    shared_dna_parent: str = "PaV-70"
