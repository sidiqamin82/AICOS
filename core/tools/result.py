from dataclasses import dataclass


@dataclass
class ToolResult:

    success: bool

    data: object = None

    error: str | None = None