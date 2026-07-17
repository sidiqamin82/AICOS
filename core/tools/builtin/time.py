from datetime import datetime

from core.tools.base import Tool
from core.tools.result import ToolResult


class TimeTool(Tool):

    name = "time"

    description = "Return current local datetime."

    parameters = {

        "type": "object",

        "properties": {},

        "required": []

    }

    def execute(

        self,

        **kwargs

    ):

        now = datetime.now()

        return ToolResult(

            success=True,

            data={

                "datetime": now.strftime(

                    "%Y-%m-%d %H:%M:%S"

                ),

                "timestamp": now.timestamp()

            }

        )