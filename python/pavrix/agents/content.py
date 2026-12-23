"""ContentAgent — Long-form writing & multilingual transcreation (22 Indic + 30 global)."""
from pavrix.agents.base import BaseAgent


class ContentAgent(BaseAgent):
    name = "content"

    def write(self, topic: str, length: int = 1000, tone: str = "neutral", lang: str = "en") -> dict:
        return {"topic": topic, "length": length, "tone": tone, "lang": lang, "text": ""}
