"""Benchmark contamination checker."""
def is_contaminated(sample: str, eval_ngrams: set[str]) -> bool:
    return sample in eval_ngrams
