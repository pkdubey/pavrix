"""Unified P3 Multimodal Pipeline (Vision + Audio + VoiceAgent + PavDiffusion)."""
from __future__ import annotations

from vision.encoder import VisionEncoder
from vision.image_gen import PavDiffusion
from voice.asr.streaming import StreamingASR
from voice.tts.vits import VITSSynthesizer
from voice.vad.model import VoiceActivityDetector


class MultimodalPipeline:
    """Connects vision, speech, and image generation into a single P3 pipeline."""

    def __init__(self, lang: str = "hi") -> None:
        self.lang = lang
        self.vision = VisionEncoder()
        self.vad = VoiceActivityDetector()
        self.asr = StreamingASR(lang=lang)
        self.tts = VITSSynthesizer()
        self.diffusion = PavDiffusion()

    def process(self, text: str, audio_pcm: bytes = b"", num_image_patches: int = 0) -> dict:
        v_tokens = self.vision.encode_patches(num_image_patches) if num_image_patches > 0 else []
        asr_out = self.asr.transcribe_chunk(audio_pcm) if audio_pcm else None
        tts_out = self.tts.synthesize(text, lang=self.lang)
        return {"text": text, "vision_tokens": len(v_tokens), "asr": asr_out, "tts": tts_out}
