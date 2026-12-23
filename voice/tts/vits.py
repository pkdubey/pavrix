"""VITS-style Text-to-Speech synthesizer."""


class VITSSynthesizer:
    def __init__(self, speaker: str = "indic-default") -> None:
        self.speaker = speaker

    def synthesize(self, text: str, lang: str = "hi") -> dict:
        return {"speaker": self.speaker, "lang": lang, "text": text, "sample_rate": 24000}
