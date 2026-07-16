from core.runtime.registry import ServiceRegistry

from core.config.config import Config
from core.logging.logger import Logger
from core.storage.storage import Storage
from core.memory.manager import MemoryManager
from core.ai.engine import AIEngine
from core.kernel.kernel import Kernel
from core.prompt.engine import PromptEngine
from core.tools.manager import ToolManager
from core.context.engine import ContextEngine


class Runtime:

    def __init__(self):

        self.services = ServiceRegistry()

        self.config = Config()

        self.logger = Logger()

        self.storage = Storage()

        self.memory = MemoryManager()

        self.ai = AIEngine(

            self.config.get(

                "ai"

            )

        )

        self.kernel = Kernel()

        self.prompt = PromptEngine(

            self

        )

        self.tools = ToolManager()

        self.context = ContextEngine(

            self

        )

        self.services.register(
            "config",
            self.config
        )

        self.services.register(
            "logger",
            self.logger
        )

        self.services.register(
            "storage",
            self.storage
        )

        self.services.register(
            "memory",
            self.memory
        )

        self.services.register(
            "ai",
            self.ai
        )

        self.services.register(
            "kernel",
            self.kernel
        )

        self.services.register(
            "prompt",
            self.prompt
        )

        self.services.register(
            "tools",
            self.tools
        )

        self.services.register(
            "context",
            self.context
        )

    def get(self, service):

        return self.services.get(service)