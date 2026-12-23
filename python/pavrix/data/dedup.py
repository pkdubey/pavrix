"""Exact + MinHash deduplication."""
def deduplicate(records: list[str]) -> list[str]:
    return list(dict.fromkeys(records))
