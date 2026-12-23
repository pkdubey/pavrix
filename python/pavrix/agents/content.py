"""ContentAgent — Long-form writing, multilingual transcreation, and PavDiffusion image generation."""
from pavrix.agents.base import BaseAgent


class ContentAgent(BaseAgent):
    name = "content"

    def write(self, topic: str, length: int = 1000, tone: str = "neutral", lang: str = "en") -> dict:
        return {"topic": topic, "length": length, "tone": tone, "lang": lang, "text": ""}

    def generate_image(
        self,
        prompt: str,
        out_path: str = "pavrix_output.png",
        width: int = 256,
        height: int = 256,
    ) -> dict:
        from vision.image_gen import PavDiffusion

        return PavDiffusion().generate(prompt=prompt, out_path=out_path, width=width, height=height)

    def run(self, prompt: str) -> dict:
        return {"agent": self.name, "prompt": prompt, "response": f"**ContentAgent** ready to draft or transcreate: *{prompt}*"}
