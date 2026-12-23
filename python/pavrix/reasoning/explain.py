"""PavExplain — Machine-auditable reasoning trace."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class ReasoningStep:
    step_index: int
    thought: str
    tools_used: tuple[str, ...]
    memories_used: tuple[str, ...]
    confidence: float


@dataclass
class AuditTrace:
    query: str
    steps: list[ReasoningStep] = field(default_factory=list)

    def add_step(
        self,
        thought: str,
        tools_used: list[str] | None = None,
        memories_used: list[str] | None = None,
        confidence: float = 1.0,
    ) -> None:
        self.steps.append(
            ReasoningStep(
                step_index=len(self.steps),
                thought=thought,
                tools_used=tuple(tools_used or ()),
                memories_used=tuple(memories_used or ()),
                confidence=confidence,
            )
        )
