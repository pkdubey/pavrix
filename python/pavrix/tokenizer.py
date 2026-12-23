"""PavTok — Zero-dependency byte-level BPE tokenizer with Indic script support."""

from __future__ import annotations

from dataclasses import dataclass, field


SPECIAL_TOKENS: dict[str, int] = {
    "<img>": 256,
    "<audio>": 257,
    "<vid>": 258,
    "<tool>": 259,
    "<think>": 260,
    "<answer>": 261,
}


def is_indic_char(ch: str) -> bool:
    """Return True if `ch` is in a major scheduled Indian script Unicode block."""
    code = ord(ch)
    return (
        0x0900 <= code <= 0x097F  # Devanagari
        or 0x0980 <= code <= 0x09FF  # Bengali
        or 0x0A00 <= code <= 0x0A7F  # Gurmukhi
        or 0x0A80 <= code <= 0x0AFF  # Gujarati
        or 0x0B00 <= code <= 0x0B7F  # Odia
        or 0x0B80 <= code <= 0x0BFF  # Tamil
        or 0x0C00 <= code <= 0x0C7F  # Telugu
        or 0x0C80 <= code <= 0x0CFF  # Kannada
        or 0x0D00 <= code <= 0x0D7F  # Malayalam
    )


@dataclass
class PavTok:
    """Byte-level BPE tokenizer with zero `<unk>` tokens."""

    vocab_size: int = 128_000
    merges: dict[tuple[int, int], int] = field(default_factory=dict)

    def train(self, corpus: list[str], num_merges: int = 256) -> None:
        """Learn frequent byte-pair merges from an in-memory corpus."""
        tokens = [b for text in corpus for b in text.encode("utf-8")]
        next_id = max(SPECIAL_TOKENS.values()) + 1
        for _ in range(num_merges):
            if len(tokens) < 2:
                break
            counts: dict[tuple[int, int], int] = {}
            for a, b in zip(tokens, tokens[1:]):
                counts[(a, b)] = counts.get((a, b), 0) + 1
            if not counts:
                break
            best_pair = max(counts, key=counts.__getitem__)
            if counts[best_pair] < 2:
                break
            self.merges[best_pair] = next_id
            merged: list[int] = []
            i = 0
            while i < len(tokens):
                if i + 1 < len(tokens) and (tokens[i], tokens[i + 1]) == best_pair:
                    merged.append(next_id)
                    i += 2
                else:
                    merged.append(tokens[i])
                    i += 1
            tokens = merged
            next_id += 1

    def encode(self, text: str) -> list[int]:
        """Encode UTF-8 text into token IDs (guaranteed zero `<unk>`)."""
        tokens = list(text.encode("utf-8"))
        for pair, new_id in self.merges.items():
            updated: list[int] = []
            i = 0
            while i < len(tokens):
                if i + 1 < len(tokens) and (tokens[i], tokens[i + 1]) == pair:
                    updated.append(new_id)
                    i += 2
                else:
                    updated.append(tokens[i])
                    i += 1
            tokens = updated
        return tokens

    def decode(self, ids: list[int]) -> str:
        """Decode token IDs back to UTF-8 text."""
        inv = {v: k for k, v in self.merges.items()}
        expanded = list(ids)
        changed = True
        while changed:
            changed = False
            next_seq: list[int] = []
            for tid in expanded:
                if tid in inv:
                    next_seq.extend(inv[tid])
                    changed = True
                else:
                    next_seq.append(tid)
            expanded = next_seq
        raw = bytes(b for b in expanded if 0 <= b <= 255)
        return raw.decode("utf-8", errors="replace")

    def fertility(self, text: str) -> float:
        """Compute tokens-per-word ratio on whitespace-delimited words."""
        words = text.split()
        if not words:
            return 0.0
        return len(self.encode(text)) / len(words)

    def save(self, path: str) -> None:
        """Save PavTok vocab size and learned BPE merges as JSON."""
        import json
        from pathlib import Path

        payload = {
            "vocab_size": self.vocab_size,
            "merges": [[a, b, tid] for (a, b), tid in self.merges.items()],
        }
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(payload), encoding="utf-8")

    @classmethod
    def load(cls, path: str) -> "PavTok":
        """Load a saved PavTok JSON artifact."""
        import json
        from pathlib import Path

        data = json.loads(Path(path).read_text(encoding="utf-8"))
        merges = {(int(a), int(b)): int(tid) for a, b, tid in data.get("merges", [])}
        return cls(vocab_size=int(data.get("vocab_size", 128_000)), merges=merges)
