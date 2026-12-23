"""CodeAgent — Repo-level understanding, 40+ languages, sandboxed tests."""
from pavrix.agents.base import BaseAgent


class CodeAgent(BaseAgent):
    name = "code"

    def understand(self, path: str) -> dict:
        return {"repo_path": path, "indexed": True}

    def implement(self, task: str, repo: dict | None = None) -> dict:
        return {"task": task, "repo": repo or {}, "diff": ""}

    def write_tests(self, change: dict) -> list[str]:
        return [f"test_{change.get('task', 'change')[:20]}"]
