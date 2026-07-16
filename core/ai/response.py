from dataclasses import dataclass

from core.ai.toolcall import ToolCall


@dataclass
class AIResponse:

    answer: str

    confidence: int = 100

    tool_call: ToolCall | None = None

    raw: dict | None = None

    def has_tool_call(self):

        return self.tool_call is not None