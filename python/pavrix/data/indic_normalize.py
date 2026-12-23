"""Unicode NFC normalization for 22 scheduled Indian languages."""
import unicodedata


def normalize_indic(text: str) -> str:
    return unicodedata.normalize("NFC", text)
