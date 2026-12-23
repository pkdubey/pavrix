"""Base class for all Pavrix domain agents."""


class BaseAgent:
    """Common interface for Pavrix domain agents."""

    name: str = "base"

    def run(self, prompt: str) -> dict:
        return {"agent": self.name, "prompt": prompt, "status": "phase0-stub"}
