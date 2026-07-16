import contextlib
import io
import traceback

from core.tools.base import Tool
from core.tools.result import ToolResult


class PythonTool(Tool):

    name = "python"

    description = "Execute Python code."

    def execute(
        self,
        code,
        **kwargs
    ):

        stdout = io.StringIO()

        try:

            with contextlib.redirect_stdout(stdout):

                exec(code, {}, {})

            return ToolResult(
                success=True,
                data={
                    "stdout": stdout.getvalue()
                }
            )

        except Exception:

            return ToolResult(
                success=False,
                error=traceback.format_exc()
            )