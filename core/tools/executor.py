from core.tools.validator import ToolValidator


class ToolExecutor:

    def __init__(self, registry):

        self.registry = registry

        self.validator = ToolValidator()

    def execute(

        self,

        name,

        **kwargs

    ):

        tool = self.registry.get(name)

        arguments = self.validator.validate(

            tool,

            kwargs

        )

        return tool.execute(

            **arguments

        )