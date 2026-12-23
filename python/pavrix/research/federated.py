"""PavFedLearn — Privacy-preserving federated LLM weight-delta aggregation."""
from __future__ import annotations


def aggregate_deltas(client_deltas: list[list[float]]) -> list[float]:
    """Compute FedAvg over client weight deltas without inspecting raw data."""
    if not client_deltas:
        return []
    dim = len(client_deltas[0])
    return [sum(delta[i] for delta in client_deltas) / len(client_deltas) for i in range(dim)]
