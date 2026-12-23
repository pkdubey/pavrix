"""Multilingual OCR (Indic + Latin scripts)."""


class MultilingualOCR:
    def extract_text(self, image_path: str, lang: str = "hi") -> dict:
        return {"image_path": image_path, "lang": lang, "text": ""}
