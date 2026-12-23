"""Voice Activity Detection (VAD) model."""


class VoiceActivityDetector:
    def __init__(self, threshold: float = 0.5) -> None:
        self.threshold = threshold

    def is_speech(self, energy: float) -> bool:
        return energy >= self.threshold
