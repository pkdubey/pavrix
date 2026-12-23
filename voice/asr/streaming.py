"""Streaming ASR (<300ms target latency)."""
TARGET_LATENCY_MS = 300


class StreamingASR:
    def __init__(self, lang: str = "hi") -> None:
        self.lang = lang

    def transcribe_chunk(self, audio_pcm: bytes) -> dict:
        return {"lang": self.lang, "bytes": len(audio_pcm), "text": ""}
