"""GeneralAgent — Sovereign conversational orchestrator, local knowledge, math, and PavSearch."""
from __future__ import annotations

import ast
import operator

from pavrix.agents.base import BaseAgent
from pavrix.reasoning.think import PavThink
from pavrix.tools.executors.web import fetch_best_online_answer, search_local_index

_SAFE_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
}

_KNOWLEDGE_BASE: list[tuple[tuple[str, ...], str]] = [
    (
        ("python",),
        "**Python** is a high-level, interpreted, general-purpose programming language created by Guido van Rossum in 1991. "
        "It is known for clean, readable syntax and supports object-oriented, procedural, and functional programming. "
        "It is widely used for web development, data science, automation, and AI/ML.",
    ),
    (
        ("rust", "cargo"),
        "**Rust** is a modern systems programming language focused on memory safety, zero-cost abstractions, and high performance "
        "without needing a garbage collector.",
    ),
    (
        ("kaun ho", "aap kaun", "app kaun", "tum kaun", "who are you", "pavrix", "who built", "softbenderai"),
        "Namaste! Main **Pavrix** hoon (*The Wind of Intelligence*), jise **Pavan Kumar Dubey (SoftBenderAI)** ne banaya hai. "
        "Main aapke sawaalon ke jawab de sakta hoon, code/Verilog likh sakta hoon, **🔍 Search** se web/local data nikal sakta hoon, "
        "**🎨 Create Image** se PNG images bana sakta hoon, aur **📷 Camera / 📎 Attach** se image ya file analyze kar sakta hoon.",
    ),
    (
        ("namaste", "hello", "hi", "hey", "kaise ho"),
        "Namaste! Main bilkul theek hoon. Aap mujhse kuch bhi pooch sakte hain — coding, science, math, search, ya image/camera se!",
    ),
    (
        ("ai", "artificial intelligence", "machine learning", "deep learning"),
        "**Artificial Intelligence (AI)** enables machines to learn patterns, reason, and solve complex tasks. "
        "**Machine Learning** learns from data, while **Deep Learning** uses multi-layer neural networks such as Transformers and State Space Models.",
    ),
    (
        ("verilog", "rtl", "chip", "fpga", "sky130"),
        "**Verilog** is a Hardware Description Language (HDL) used to model digital circuits at the Register-Transfer Level (RTL) for ASICs and FPGAs.",
    ),
]


def _try_eval_math(expr: str) -> float | None:
    cleaned = expr.strip().rstrip("?").replace("what is", "").replace("calculate", "").strip()
    if not cleaned or not any(ch.isdigit() for ch in cleaned):
        return None
    try:
        node = ast.parse(cleaned, mode="eval").body
    except SyntaxError:
        return None

    def _eval(n: ast.AST) -> float:
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return float(n.value)
        if isinstance(n, ast.BinOp) and type(n.op) in _SAFE_OPS:
            return _SAFE_OPS[type(n.op)](_eval(n.left), _eval(n.right))
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            return -_eval(n.operand)
        raise ValueError("unsupported expression")

    try:
        return _eval(node)
    except Exception:
        return None


class GeneralAgent(BaseAgent):
    name = "general"

    def __init__(self) -> None:
        self._custom_facts: dict[str, str] = {}
        self._think = PavThink()

    def teach(self, topic: str, answer: str) -> None:
        """Teach Pavrix a new local fact at runtime."""
        self._custom_facts[topic.lower().strip()] = answer

    def search(self, query: str, top_k: int = 5) -> dict:
        """Search the sovereign index for ranked snippets, links, and related queries."""
        return search_local_index(query, top_k=top_k)

    def run(self, prompt: str) -> dict:
        q = prompt.strip()
        ql = q.lower()

        for topic, ans in self._custom_facts.items():
            if topic in ql:
                return {"agent": self.name, "prompt": q, "response": ans}

        math_val = _try_eval_math(ql)
        if math_val is not None:
            formatted = int(math_val) if math_val.is_integer() else round(math_val, 6)
            return {"agent": self.name, "prompt": q, "response": f"The result is **{formatted}**."}

        for keywords, answer in _KNOWLEDGE_BASE:
            if any(kw in ql for kw in keywords):
                return {"agent": self.name, "prompt": q, "response": answer}

        search_res = search_local_index(q, top_k=3, live=False)
        if search_res["results"]:
            lines = [f"- **{h['title']}**: {h['snippet']} ({h['url']})" for h in search_res["results"]]
            return {"agent": self.name, "prompt": q, "response": "Here is what I found:\n" + "\n".join(lines)}

        best = fetch_best_online_answer(q)
        if best:
            src = f"\n\nSource: {best['url']}" if best.get("url") else ""
            return {"agent": self.name, "prompt": q, "response": f"**{best['title']}** — {best['extract']}{src}"}

        thought = self._think.reason(q)
        return {
            "agent": self.name,
            "prompt": q,
            "response": (
                f"Maine aapka sawaal **\"{q}\"** `PavThink` ke saath analyze kiya (confidence: `{thought['confidence']:.2f}`). "
                f"Live web data nikalne ke liye neeche **🔍 Search** on karke poochhein, ya **📎 Attach / 📷 Camera** se image/file bhejein."
            ),
        }
