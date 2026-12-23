"""PaV-Engine (Python runtime) — Paged KV cache, speculative decoding, batching, quantization."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class PagedKVCache:
    page_size: int = 16
    pages: dict[int, list[list[float]]] = field(default_factory=dict)

    def append(self, page_id: int, kv_vec: list[float]) -> None:
        self.pages.setdefault(page_id, []).append(kv_vec)


class ContinuousBatcher:
    def __init__(self, max_batch_size: int = 32) -> None:
        self.max_batch_size = max_batch_size
        self._queue: list[str] = []

    def enqueue(self, prompt: str) -> None:
        self._queue.append(prompt)

    def next_batch(self) -> list[str]:
        batch = self._queue[: self.max_batch_size]
        self._queue = self._queue[self.max_batch_size :]
        return batch


def speculative_decode(draft_tokens: list[int], target_accept_mask: list[bool]) -> list[int]:
    """Accept longest prefix of draft tokens verified by target model."""
    accepted: list[int] = []
    for tok, ok in zip(draft_tokens, target_accept_mask):
        if not ok:
            break
        accepted.append(tok)
    return accepted


def quantize_int8(vec: list[float]) -> tuple[list[int], float]:
    """Symmetric INT8 quantization."""
    max_abs = max((abs(v) for v in vec), default=1.0) or 1.0
    scale = max_abs / 127.0
    q = [max(-127, min(127, round(v / scale))) for v in vec]
    return q, scale


def quantize_int4(vec: list[float]) -> tuple[list[int], float]:
    """Symmetric INT4 quantization (-7..7)."""
    max_abs = max((abs(v) for v in vec), default=1.0) or 1.0
    scale = max_abs / 7.0
    q = [max(-7, min(7, round(v / scale))) for v in vec]
    return q, scale


def quantize_fp8(vec: list[float]) -> tuple[list[float], float]:
    """E4M3-style FP8 range-clamped quantization."""
    max_abs = max((abs(v) for v in vec), default=1.0) or 1.0
    scale = max_abs / 448.0
    q = [round(v / scale, 2) for v in vec]
    return q, scale
