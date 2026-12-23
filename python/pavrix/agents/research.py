"""ResearchAgent — Literature synthesis, hypotheses, experiment design, LaTeX papers."""
from pavrix.agents.base import BaseAgent


class ResearchAgent(BaseAgent):
    name = "research"

    def __init__(self) -> None:
        self.topic: str = ""

    def set_topic(self, topic: str) -> None:
        self.topic = topic

    def generate_hypotheses(self, n: int = 5) -> list[str]:
        return [f"Hypothesis {i + 1} for {self.topic}" for i in range(n)]

    def design_experiment(self, hypothesis: str) -> dict:
        return {"hypothesis": hypothesis, "controls": ["baseline"], "metric": "loss"}

    def write_paper(self, experiment: dict, format: str = "latex") -> str:
        return f"% Pavrix ResearchAgent ({format}) stub for {experiment.get('hypothesis', '')}"

    def run(self, prompt: str) -> dict:
        self.set_topic(prompt)
        hyps = self.generate_hypotheses(n=2)
        return {
            "agent": self.name,
            "prompt": prompt,
            "hypotheses": hyps,
            "response": "**ResearchAgent** formulated hypotheses for *" + prompt + "*:\n" + "\n".join(f"- {h}" for h in hyps),
        }
