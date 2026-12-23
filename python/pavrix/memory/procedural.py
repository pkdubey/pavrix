"""Procedural memory store for learned tool-use policies."""
from __future__ import annotations


class ProceduralMemory:
    """Maps task intents to verified tool-execution sequences."""

    def __init__(self) -> None:
        self._policies: dict[str, list[str]] = {}

    def register_policy(self, intent: str, steps: list[str]) -> None:
        self._policies[intent] = list(steps)

    def get_policy(self, intent: str) -> list[str]:
        return list(self._policies.get(intent, []))
