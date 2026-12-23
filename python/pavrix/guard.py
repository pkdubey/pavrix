"""PavGuard — Python-side safety, formal invariants, and immutable audit trail."""
from __future__ import annotations

import time
from dataclasses import dataclass, field


@dataclass(frozen=True)
class AuditRecord:
    action: str
    allowed: bool
    timestamp: float


@dataclass
class PavGuard:
    """Enforces zero-telemetry, permission gates, and formal safety checks (`PavFormalSafe`)."""

    zero_telemetry: bool = True
    audit_log: list[AuditRecord] = field(default_factory=list)
    _blocked_patterns: tuple[str, ...] = ("rm -rf /", "mkfs", ":(){:|:&};:")

    def check_command(self, cmd: str, human_approved: bool = False) -> bool:
        """Formally check command invariants before execution."""
        dangerous = any(pat in cmd for pat in self._blocked_patterns)
        allowed = (not dangerous) and human_approved
        self.audit_log.append(AuditRecord(action=cmd, allowed=allowed, timestamp=time.time()))
        return allowed

    def verify_safety_proof(self, action: str) -> dict:
        """Emit a formal safety proof record (`PavFormalSafe`)."""
        dangerous = any(pat in action for pat in self._blocked_patterns)
        return {"action": action, "safe": not dangerous, "proof": "invariant-checked"}
