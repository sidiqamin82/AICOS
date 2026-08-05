from core.tools.validator import ToolValidator


class ToolExecutor:

    def __init__(self, registry):

        self.registry = registry

        self.validator = ToolValidator()

    def execute(

        self,

        name,

        **kwargs,

    ):

        tool = self.registry.get(name)

        if tool is None:

            raise ValueError(f"Unknown tool: {name}")

        arguments = self.validator.validate(

            tool,

            kwargs,

        )

        return tool.handler(

            **arguments,

        )