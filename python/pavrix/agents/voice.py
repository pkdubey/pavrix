"""VoiceAgent — Streaming Conformer ASR, VITS TTS, wake-word, and VAD."""
from pavrix.agents.base import BaseAgent


class VoiceAgent(BaseAgent):
    name = "voice"

    def __init__(self, lang: str = "hi") -> None:
        self.lang = lang

    def start_listening(self, wake_word: str = "hey pavrix") -> dict:
        return {"lang": self.lang, "wake_word": wake_word, "status": "listening-stub"}

    def run(self, prompt: str) -> dict:
        return {"agent": self.name, "prompt": prompt, "response": f"**VoiceAgent (`{self.lang}`)** processed speech/text: *{prompt}*"}
