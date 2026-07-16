class ToolValidator:

    def validate(

        self,

        tool,

        arguments

    ):

        if tool is None:

            raise ValueError("Tool not found.")

        if arguments is None:

            return {}

        if not isinstance(arguments, dict):

            raise TypeError("Tool arguments must be dict.")

        return arguments