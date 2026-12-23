"""Semantic memory store backed by an in-memory subject-predicate-object graph."""
from __future__ import annotations


class SemanticMemory:
    """Stores verified factual triples `(subject, relation, obj)`."""

    def __init__(self) -> None:
        self._triples: set[tuple[str, str, str]] = set()

    def assert_fact(self, subject: str, relation: str, obj: str) -> None:
        self._triples.add((subject, relation, obj))

    def query(self, subject: str | None = None, relation: str | None = None) -> list[tuple[str, str, str]]:
        return [
            (s, r, o)
            for (s, r, o) in sorted(self._triples)
            if (subject is None or s == subject) and (relation is None or r == relation)
        ]
