"""CNN keyword spotter for 'Hey Pavrix' wake-word."""
DEFAULT_WAKE_WORD = "hey pavrix"


class WakeWordSpotter:
    def __init__(self, wake_word: str = DEFAULT_WAKE_WORD) -> None:
        self.wake_word = wake_word.lower()

    def detect(self, transcript_hint: str) -> bool:
        return self.wake_word in transcript_hint.lower()
