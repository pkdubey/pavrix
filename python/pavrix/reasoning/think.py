"""Core PavThink latent reasoning loop (ToT + PRM + Self-Critique + PavExplain)."""
from __future__ import annotations

from pavrix.reasoning.confidence import estimate_confidence
from pavrix.reasoning.critique import critique_cycle
from pavrix.reasoning.explain import AuditTrace
from pavrix.reasoning.prm import score_step
from pavrix.reasoning.tot import search_paths


class PavThink:
    def reason(self, query: str, branches: int = 3) -> dict:
        paths = search_paths(query, branches=branches)
        step_scores = [score_step(p) for p in paths]
        best_path = paths[step_scores.index(max(step_scores))] if paths else query
        refined = critique_cycle(best_path)
        conf = estimate_confidence(step_scores)

        trace = AuditTrace(query=query)
        trace.add_step(f"Explored {len(paths)} ToT branches", tools_used=["tot", "prm"], confidence=conf)
        trace.add_step(f"Refined via Actor->Critic->Reviser->Judge: {refined}", tools_used=["critique"], confidence=conf)

        return {
            "query": query,
            "answer": refined,
            "confidence": conf,
            "trace": trace.steps,
        }
