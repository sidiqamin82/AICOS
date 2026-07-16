class ToolRegistry:

    def __init__(self):

        self._tools = {}

    def register(self, tool):

        self._tools[

            tool.name.lower()

        ] = tool

    def unregister(self, name):

        self._tools.pop(

            name.lower(),

            None

        )

    def get(self, name):

        return self._tools.get(

            name.lower()

        )

    def list(self):

        return sorted(

            self._tools.keys()

        )