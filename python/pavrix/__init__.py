"""Pavrix — From-scratch sovereign AI system by SoftBenderAI."""

from pavrix import agents
from pavrix.agents import GeneralAgent

__version__ = "0.0.1a0"


def run(prompt: str, agent: str = "general") -> dict:
    """Route a high-level prompt to the requested Pavrix domain agent."""
    selected = agents.get_agent(agent)
    return selected.run(prompt)


__all__ = ["__version__", "agents", "GeneralAgent", "run"]
