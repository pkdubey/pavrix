"""CodeAgent — Multi-language, typo-tolerant code generator (Python, PHP, JS, Java, C++, Rust)."""
from __future__ import annotations

import difflib

from pavrix.agents.base import BaseAgent

_RECIPES: dict[str, dict[str, str]] = {
    "fibonacci": {
        "python": "def fib(n: int) -> list[int]:\n    a, b = 0, 1\n    out = []\n    for _ in range(n):\n        out.append(a)\n        a, b = b, a + b\n    return out\n\nprint(fib(10))",
        "php": "<?php\nfunction fibonacci(int $n): array {\n    $a = 0; $b = 1; $out = [];\n    for ($i = 0; $i < $n; $i++) {\n        $out[] = $a;\n        [$a, $b] = [$b, $a + $b];\n    }\n    return $out;\n}\nprint_r(fibonacci(10));",
        "javascript": "function fibonacci(n) {\n  let a = 0, b = 1, out = [];\n  for (let i = 0; i < n; i++) { out.push(a); [a, b] = [b, a + b]; }\n  return out;\n}\nconsole.log(fibonacci(10));",
        "java": "for (int i = 0, a = 0, b = 1; i < 10; i++) {\n    System.out.print(a + \" \");\n    int next = a + b; a = b; b = next;\n}",
        "cpp": "int a = 0, b = 1;\nfor (int i = 0; i < 10; ++i) {\n    std::cout << a << \" \";\n    int next = a + b; a = b; b = next;\n}",
    },
    "palindrome": {
        "python": "def is_palindrome(val: int | str) -> bool:\n    s = str(val)\n    return s == s[::-1]\n\nprint(is_palindrome(121))",
        "php": "<?php\nfunction isPalindrome($val): bool {\n    $s = (string)$val;\n    return $s === strrev($s);\n}\nvar_dump(isPalindrome(121));",
        "javascript": "const isPalindrome = (v) => String(v) === String(v).split('').reverse().join('');\nconsole.log(isPalindrome(121));",
    },
    "reverse": {
        "python": "def reverse_string(s: str) -> str:\n    return s[::-1]\n\nprint(reverse_string('Pavrix'))",
        "php": "<?php\necho strrev('Pavrix');",
        "javascript": "console.log('Pavrix'.split('').reverse().join(''));",
    },
    "prime": {
        "python": "def is_prime(n: int) -> bool:\n    return n > 1 and all(n % i != 0 for i in range(2, int(n ** 0.5) + 1))\n\nprint(is_prime(17))",
        "php": "<?php\nfunction isPrime(int $n): bool {\n    if ($n < 2) return false;\n    for ($i = 2; $i * $i <= $n; $i++) if ($n % $i === 0) return false;\n    return true;\n}",
    },
    "factorial": {
        "python": "def factorial(n: int) -> int:\n    res = 1\n    for i in range(2, n + 1): res *= i\n    return res",
        "php": "<?php\nfunction factorial(int $n): int {\n    $res = 1;\n    for ($i = 2; $i <= $n; $i++) $res *= $i;\n    return $res;\n}",
    },
    "armstrong": {
        "python": "def is_armstrong(n: int) -> bool:\n    d = [int(c) for c in str(n)]\n    return sum(x ** len(d) for x in d) == n",
    },
    "search": {
        "python": "def binary_search(arr: list[int], target: int) -> int:\n    lo, hi = 0, len(arr) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        if arr[mid] == target: return mid\n        if arr[mid] < target: lo = mid + 1\n        else: hi = mid - 1\n    return -1",
    },
}

_ALIASES: dict[str, tuple[str, ...]] = {
    "fibonacci": ("fibonacci", "fabnocci", "fibonaci", "fib"),
    "palindrome": ("palindrome", "panidrome", "palindrom"),
    "reverse": ("reverse", "revers"),
    "prime": ("prime", "prim"),
    "factorial": ("factorial", "factrial"),
    "armstrong": ("armstrong",),
    "search": ("binary", "sort"),
}


def _detect_lang(ql: str) -> str:
    for lang in ("php", "javascript", "java", "cpp", "rust", "python"):
        if lang in ql:
            return lang
    if "js" in ql.split():
        return "javascript"
    if "c++" in ql:
        return "cpp"
    return "python"


class CodeAgent(BaseAgent):
    name = "code"

    def understand(self, path: str) -> dict:
        return {"repo_path": path, "indexed": True}

    def implement(self, task: str, repo: dict | None = None) -> dict:
        return {"task": task, "repo": repo or {}, "diff": ""}

    def write_tests(self, change: dict) -> list[str]:
        return [f"test_{change.get('task', 'change')[:20]}"]

    def run(self, prompt: str) -> dict:
        ql = prompt.lower()
        words = [w.strip("?,.") for w in ql.split()]
        lang = _detect_lang(ql)
        impl = self.implement(prompt)

        if "rest api" in ql and lang == "rust":
            code = "use std::net::TcpListener;\nfn main() {\n    let _l = TcpListener::bind(\"127.0.0.1:8080\").unwrap();\n    println!(\"Listening on 8080\");\n}"
            return {**impl, "response": f"Here is a minimal Rust server starter:\n```rust\n{code}\n```"}

        for topic, aliases in _ALIASES.items():
            matched = any(a in ql for a in aliases) or any(
                difflib.get_close_matches(w, aliases, n=1, cutoff=0.62) for w in words
            )
            if matched:
                snippets = _RECIPES[topic]
                chosen_lang = lang if lang in snippets else "python"
                code = snippets[chosen_lang]
                return {
                    **impl,
                    "response": f"Here is the **{topic.title()}** program in **{chosen_lang.upper()}**:\n```{chosen_lang}\n{code}\n```",
                }

        return {
            **impl,
            "response": (
                f"Batayein aapko kis language (`Python`, `PHP`, `JavaScript`, `Java`, `C++`) aur task ka code chahiye "
                f"(jaise *'fibonacci series in php'*, *'palindrome in python'*, *'prime number'*)."
            ),
        }
