from core.tools.registry import ToolRegistry
from core.tools.executor import ToolExecutor

from core.tools.builtin.time import TimeTool
from core.tools.builtin.filesystem import FilesystemTool
from core.tools.builtin.python import PythonTool
from core.tools.builtin.browser import BrowserTool


class ToolManager:

    def __init__(self):

        self.registry = ToolRegistry()

        self.executor = ToolExecutor(

            self.registry

        )

        self._register_builtin()

    def _register_builtin(self):

        self.register(TimeTool())

        self.register(FilesystemTool())

        self.register(PythonTool())

        self.register(BrowserTool())

    def register(self, tool):

        self.registry.register(tool)

    def unregister(self, name):

        self.registry.unregister(name)

    def get(self, name):

        return self.registry.get(name)

    def list(self):

        return self.registry.list()

    def execute(

        self,

        name,

        **kwargs

    ):

        return self.executor.execute(

            name,

            **kwargs

        )