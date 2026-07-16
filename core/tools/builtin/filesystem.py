from pathlib import Path

from core.tools.base import Tool
from core.tools.result import ToolResult


class FilesystemTool(Tool):

    name = "filesystem"

    description = "Filesystem operations."

    def execute(

        self,

        action="list",

        path=".",

        **kwargs

    ):

        try:

            target = Path(path)

            if action == "list":

                return ToolResult(

                    success=True,

                    data=[

                        {

                            "name": p.name,

                            "is_dir": p.is_dir()

                        }

                        for p in target.iterdir()

                    ]

                )

            if action == "read":

                return ToolResult(

                    success=True,

                    data=target.read_text(

                        encoding="utf-8"

                    )

                )

            return ToolResult(

                success=False,

                error=f"Unknown action: {action}"

            )

        except Exception as e:

            return ToolResult(

                success=False,

                error=str(e)

            )