"""Process Reward Model (PRM) step scorer."""
def score_step(step: str) -> float:
    return 1.0 if step else 0.0
