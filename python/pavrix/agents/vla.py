"""PavVLA — Unified Vision-Language-Action interface for robotics."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class VLAAction:
    joint_deltas: tuple[float, ...]
    gripper_open: bool
    confidence: float


class PavVLA:
    """Single-architecture Vision-Language-Action controller."""

    def predict_action(self, instruction: str, image_tokens: list[int] | None = None) -> VLAAction:
        _ = (instruction, image_tokens)
        return VLAAction(joint_deltas=(0.0, 0.0, 0.0, 0.0, 0.0, 0.0), gripper_open=True, confidence=1.0)
