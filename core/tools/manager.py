from core.tools.registry import ToolRegistry
from core.tools.executor import ToolExecutor


class ToolManager:

    def __init__(self):

        self.registry = ToolRegistry()

        self.executor = ToolExecutor(

            self.registry

        )

    def register(

        self,

        name,

        description,

        category,

        handler,

    ):

        self.registry.register(

            name=name,

            description=description,

            category=category,

            handler=handler,

        )

    def unregister(

        self,

        name,

    ):

        self.registry._tools.pop(

            name,

            None,

        )

    def get(

        self,

        name,

    ):

        return self.registry.get(

            name,

        )

    def list(self):

        return self.registry.all()

    def all(self):

        return self.registry.all()

    def execute(

        self,

        name,

        **kwargs,

    ):

        return self.executor.execute(

            name,

            **kwargs,

        )