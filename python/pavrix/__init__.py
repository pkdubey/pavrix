"""Pavrix — From-scratch sovereign AI system by SoftBenderAI."""

from pavrix import agents
from pavrix.agents import GeneralAgent
from pavrix.guard import PavGuard
from pavrix.quantum import QuantumBackend
from pavrix.tokenizer import PavTok

__version__ = "0.0.1a0"


def auto_route_agent(prompt: str) -> str:
    """Automatically infer the best domain agent from a user prompt (typo-tolerant)."""
    import difflib

    q = prompt.lower()
    words = [w.strip("?,.") for w in q.split()]
    if any(k in q for k in ("verilog", "vhdl", "rtl", "sky130", "gf180", "fpga", "adder", "chip")):
        return "chip"
    if any(k in q for k in ("drug", "molecule", "smiles", "admet", "protein", "egfr", "docking")):
        return "drug"
    if any(k in q for k in ("robot", "kinematics", "slam", "ur5", "rrt*", "gripper")):
        return "robotics"
    if any(k in q for k in ("research paper", "hypothesis", "latex", "literature review")):
        return "research"
    code_kw = (
        "reverse", "function", "rest api", "script", "algorithm", "fibonacci", "fabnocci", "sort", "code",
        "bug", "palindrome", "panidrome", "prime", "factorial", "armstrong", "binary search", "program", "write",
    )
    if any(k in q for k in code_kw) or any(difflib.get_close_matches(w, code_kw, n=1, cutoff=0.62) for w in words):
        return "code"
    return "general"


def run(prompt: str, agent: str = "auto") -> dict:
    """Route a high-level prompt to the requested (or auto-detected) Pavrix domain agent."""
    target = auto_route_agent(prompt) if agent == "auto" else agent
    selected = agents.get_agent(target)
    return selected.run(prompt)


def generate_image(prompt: str, out_path: str = "pavrix_output.png", width: int = 256, height: int = 256) -> dict:
    """Generate an image from a text prompt using PavDiffusion."""
    return agents.ContentAgent().generate_image(prompt=prompt, out_path=out_path, width=width, height=height)


def search(query: str, top_k: int = 5) -> dict:
    """Search PavSearch for ranked content snippets, related links, and related queries."""
    return GeneralAgent().search(query, top_k=top_k)


__all__ = ["__version__", "agents", "GeneralAgent", "PavGuard", "PavTok", "QuantumBackend", "generate_image", "run", "search"]
