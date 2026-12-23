"""PavNativeIndic — Native Indic reasoning without English translation pivot."""
from __future__ import annotations

from pavrix.data.indic_normalize import normalize_indic
from pavrix.tokenizer import is_indic_char


def detect_indic_ratio(text: str) -> float:
    """Return fraction of characters in `text` belonging to Indic scripts."""
    chars = [c for c in text if not c.isspace()]
    if not chars:
        return 0.0
    return sum(1 for c in chars if is_indic_char(c)) / len(chars)


def prepare_native_indic_prompt(text: str) -> dict:
    """Normalize Indic text natively without pivoting through English."""
    normalized = normalize_indic(text)
    return {
        "normalized": normalized,
        "indic_ratio": detect_indic_ratio(normalized),
        "pivot_language": None,
    }
