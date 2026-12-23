"""Sandboxed shell executor gated by PavGuard."""
from pavrix.guard import PavGuard

_GUARD = PavGuard()


def execute_shell(cmd: str, human_approved: bool = False) -> dict:
    allowed = _GUARD.check_command(cmd, human_approved=human_approved)
    if not allowed:
        return {"cmd": cmd, "blocked": True, "reason": "Requires PavGuard approval"}
    return {"cmd": cmd, "blocked": False, "status": "approved-sandbox-stub"}
