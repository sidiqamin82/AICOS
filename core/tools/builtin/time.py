from datetime import datetime

from core.tools.base import Tool
from core.tools.result import ToolResult


class TimeTool(Tool):

    name = "time"

    description = "Current local time."

    def execute(self, **kwargs):

        now = datetime.now()

        return ToolResult(

            success=True,

            data={

                "datetime": now.isoformat(

                    sep=" ",

                    timespec="seconds"

                ),

                "timestamp": now.timestamp()

            }

        )