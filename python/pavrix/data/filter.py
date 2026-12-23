"""Quality filtering heuristics."""
def passes_quality(text: str, min_chars: int = 10) -> bool:
    return len(text.strip()) >= min_chars
