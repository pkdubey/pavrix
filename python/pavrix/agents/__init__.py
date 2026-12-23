"""Pavrix 8 built-in domain agents."""

from pavrix.agents.base import BaseAgent
from pavrix.agents.chip import ChipDesignAgent
from pavrix.agents.code import CodeAgent
from pavrix.agents.content import ContentAgent
from pavrix.agents.drug import DrugDiscoveryAgent
from pavrix.agents.general import GeneralAgent
from pavrix.agents.research import ResearchAgent
from pavrix.agents.robotics import RoboticsAgent
from pavrix.agents.voice import VoiceAgent

_REGISTRY: dict[str, type[BaseAgent]] = {
    "chip": ChipDesignAgent,
    "drug": DrugDiscoveryAgent,
    "robotics": RoboticsAgent,
    "research": ResearchAgent,
    "code": CodeAgent,
    "content": ContentAgent,
    "voice": VoiceAgent,
    "general": GeneralAgent,
}


def get_agent(name: str) -> BaseAgent:
    """Instantiate a domain agent by registry key."""
    cls = _REGISTRY.get(name.lower())
    if cls is None:
        raise ValueError(f"Unknown Pavrix agent: {name!r}")
    return cls()


__all__ = [
    "BaseAgent",
    "ChipDesignAgent",
    "DrugDiscoveryAgent",
    "RoboticsAgent",
    "ResearchAgent",
    "CodeAgent",
    "ContentAgent",
    "VoiceAgent",
    "GeneralAgent",
    "get_agent",
]
