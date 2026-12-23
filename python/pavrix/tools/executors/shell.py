"""Sandboxed shell executor."""
def execute_shell(cmd: str) -> dict:
    return {"cmd": cmd, "blocked": True, "reason": "Requires PavGuard approval"}
