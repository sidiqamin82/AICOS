from core.config.config import load_config

from core.ai.engine import AIEngine

from core.memory.manager import MemoryManager

from core.context.engine import ContextEngine

from core.tools.manager import ToolManager


class Runtime:

    def __init__(self):

        self.config = load_config()

        self.memory = MemoryManager()

        self.context = ContextEngine(

            self.memory

        )

        self.tools = ToolManager()

        self.ai = AIEngine(

            self.config,

            tools=self.tools,

            memory=self.memory

        )

        self.memory.attach_ai(

            self.ai

        )

    def ask(

        self,

        prompt,

        schema=None

    ):

        return self.ai.ask(

            prompt,

            schema=schema

        )

    def tool(

        self,

        name,

        **kwargs

    ):

        return self.tools.execute(

            name,

            **kwargs

        )