import subprocess
import sys

from core.tools.base import Tool
from core.tools.result import ToolResult


class PythonTool(Tool):

    name = "python"

    description = "Execute local Python script."

    def execute(

        self,

        script,

        args=None,

        **kwargs

    ):

        args = args or []

        try:

            process = subprocess.run(

                [

                    sys.executable,

                    script,

                    *args

                ],

                capture_output=True,

                text=True

            )

            return ToolResult(

                success=process.returncode == 0,

                data={

                    "stdout": process.stdout,

                    "stderr": process.stderr,

                    "returncode": process.returncode

                }

            )

        except Exception as e:

            return ToolResult(

                success=False,

                error=str(e)

            )