from core.tools.base import Tool
from core.tools.result import ToolResult


class BrowserTool(Tool):

    name = "browser"

    description = "Reserved browser automation tool."

    def execute(

        self,

        **kwargs

    ):

        return ToolResult(

            success=False,

            error="Browser Tool is not implemented yet."

        )