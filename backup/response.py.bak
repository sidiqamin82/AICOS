from dataclasses import dataclass

from core.ai.toolcall import ToolCall


@dataclass
class AIResponse:

    answer: str

    tool_call: ToolCall | None = None

    confidence: int = 100