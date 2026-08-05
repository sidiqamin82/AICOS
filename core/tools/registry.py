from dataclasses import dataclass


@dataclass
class ToolInfo:

    name: str

    description: str

    category: str

    handler: callable


class ToolRegistry:

    def __init__(self):

        self._tools = {}

    def register(

        self,

        name,

        description,

        category,

        handler,

    ):

        self._tools[name] = ToolInfo(

            name=name,

            description=description,

            category=category,

            handler=handler,

        )

    def get(

        self,

        name,

    ):

        return self._tools.get(name)

    def all(self):

        return list(

            self._tools.values()

        )

    def categories(self):

        return sorted(

            {

                tool.category

                for tool in self._tools.values()

            }

        )