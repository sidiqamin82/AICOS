from core.tools.base import BaseTool


class EchoTool(BaseTool):

    name = "echo"

    description = "Echo Tool"

    def execute(self, text):

        return {
            "echo": text
        }