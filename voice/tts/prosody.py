"""Prosody & Indic accent control."""


class ProsodyController:
    def apply(self, pitch: float = 1.0, rate: float = 1.0) -> dict:
        return {"pitch": pitch, "rate": rate}
