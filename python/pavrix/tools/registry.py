"""Tool registry."""
class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, object] = {}
