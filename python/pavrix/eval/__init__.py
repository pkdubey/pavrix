"""Reproducible benchmark evaluation suite."""
from __future__ import annotations

SUPPORTED_BENCHMARKS = (
    "mmlu",
    "gsm8k",
    "math",
    "humaneval",
    "mbpp",
    "swe_bench_verified",
    "gpqa",
    "hindi_mmlu",
    "tamil_mmlu",
    "bengali_mmlu",
    "agent_bench",
)


def score_predictions(predictions: list[str], references: list[str]) -> float:
    """Compute exact-match accuracy over `(prediction, reference)` pairs."""
    if not references:
        return 0.0
    matches = sum(1 for p, r in zip(predictions, references) if p.strip() == r.strip())
    return matches / len(references)


def run_eval(benchmark: str) -> dict:
    if benchmark not in SUPPORTED_BENCHMARKS:
        raise ValueError(f"Unknown benchmark: {benchmark!r}")
    return {"benchmark": benchmark, "status": "phase0-harness-ready"}
