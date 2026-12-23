"""Base class for all Pavrix domain agents with recursive `PavMultiAgent` spawning."""
from __future__ import annotations


class BaseAgent:
    """Common interface for Pavrix domain agents."""

    name: str = "base"

    def run(self, prompt: str) -> dict:
        return {"agent": self.name, "prompt": prompt, "status": "phase0-stub"}

    def spawn(self, agent_name: str) -> "BaseAgent":
        """Recursively spawn a specialized sub-agent (`PavMultiAgent`)."""
        from pavrix.agents import get_agent

        return get_agent(agent_name)
