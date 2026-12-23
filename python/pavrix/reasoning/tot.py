"""Tree-of-Thought search with backtracking."""
def search_paths(prompt: str, branches: int = 3) -> list[str]:
    return [f"{prompt} [branch {i}]" for i in range(branches)]
