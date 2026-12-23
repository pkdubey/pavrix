"""PavQuantumReady — Backend abstraction layer for quantum-accelerated inference."""
from __future__ import annotations

from dataclasses import dataclass


SUPPORTED_QUANTUM_BACKENDS = ("simulator", "ibm", "ionq", "rigetti")


@dataclass
class QuantumBackend:
    provider: str = "simulator"

    def __post_init__(self) -> None:
        if self.provider not in SUPPORTED_QUANTUM_BACKENDS:
            raise ValueError(f"Unsupported quantum provider: {self.provider!r}")

    def status(self) -> dict:
        return {"provider": self.provider, "ready": True}
