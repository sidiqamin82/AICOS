from core.tools.registry import ToolRegistry

from core.tools.builtin.time import TimeTool
from core.tools.builtin.filesystem import FilesystemTool
from core.tools.builtin.python import PythonTool
from core.tools.builtin.browser import BrowserTool


class ToolManager:

    def __init__(self):

        self.registry = ToolRegistry()

        self._register_builtin()

    def _register_builtin(self):

        self.register(

            TimeTool()

        )

        self.register(

            FilesystemTool()

        )

        self.register(

            PythonTool()

        )

        self.register(

            BrowserTool()

        )

    def register(self, tool):

        self.registry.register(tool)

    def unregister(self, name):

        self.registry.unregister(name)

    def get(self, name):

        return self.registry.get(name)

    def list(self):

        return self.registry.list()

    def execute(self, name, **kwargs):

        tool = self.get(name)

        if tool is None:

            raise ValueError(

                f"Unknown Tool : {name}"

            )

        return tool.execute(**kwargs)