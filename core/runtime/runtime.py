from core.config.config import load_config

from core.ai.engine import AIEngine

from core.memory.manager import MemoryManager

from core.context.engine import ContextEngine

from core.tools.manager import ToolManager

from core.agent.registry import AgentRegistry

from core.agent.orchestrator import Orchestrator

from core.kernel.kernel import Kernel

from core.loader import AgentLoader

from core.planner.executor import PlannerExecutor

from core.messaging.broker import MessageBroker

from core.collaboration.workspace import SharedWorkspace

from core.collaboration.broadcast import BroadcastBus

from core.collaboration.request import RequestBus

from core.collaboration.consensus import Consensus

from core.collaboration.swarm import SwarmExecutor

from core.tools import FilesystemTool

from core.tools import TerminalTool

from core.tools import HTTPTool

from core.tools import GitTool

from core.tools.builtin.time import TimeTool
from core.tools.builtin.python import PythonTool

from core.events import EventBus


class Runtime:

    def __init__(self):

        self.config = load_config()

        self.kernel = Kernel()

        self.memory = MemoryManager()

        self.context = ContextEngine(

            self.memory

        )

        self.broadcast = BroadcastBus()

        self.request = RequestBus()

        self.consensus = Consensus()

        self.swarm = SwarmExecutor()

        self.events = EventBus()

        self.tools = ToolManager()

        self.filesystem = FilesystemTool()

        self.terminal = TerminalTool()

        self.http = HTTPTool()

        self.git = GitTool()

        self.time_tool = TimeTool()
        self.python_tool = PythonTool()

        self.ai = AIEngine(

            self.config,

            tools=self.tools,

            memory=self.memory,

        )

        self.memory.attach_ai(

            self.ai

        )

        self.broker = MessageBroker()

        self.agents = AgentRegistry()

        self.orchestrator = Orchestrator(

            self.agents,

            broker=self.broker,

        )

        self.workspace = SharedWorkspace()

        self.planner = PlannerExecutor(

            self

        )

        self.tools.register(

            name="read_file",

            description="Read file",

            category="filesystem",

            handler=self.filesystem.read,

        )

        self.tools.register(

            name="write_file",

            description="Write file",

            category="filesystem",

            handler=self.filesystem.write,

        )

        self.tools.register(

            name="append_file",

            description="Append file",

            category="filesystem",

            handler=self.filesystem.append,

        )

        self.tools.register(

            name="list_files",

            description="List files",

            category="filesystem",

            handler=self.filesystem.list,

        )

        self.tools.register(

            name="delete_file",

            description="Delete file",

            category="filesystem",

            handler=self.filesystem.delete,

        )

        self.tools.register(

            name="terminal",

            description="Execute terminal command",

            category="terminal",

            handler=self.terminal.run,

        )

        self.tools.register(

            name="http_get",

            description="HTTP GET",

            category="network",

            handler=self.http.get,

        )

        self.tools.register(

            name="http_post",

            description="HTTP POST",

            category="network",

            handler=self.http.post,

        )

        self.tools.register(

            name="git_status",

            description="Git status",

            category="git",

            handler=self.git.status,

        )

        self.tools.register(

            name="git_branch",

            description="Git branch",

            category="git",

            handler=self.git.branch,

        )

        self.tools.register(

            name="git_log",

            description="Git log",

            category="git",

            handler=self.git.log,

        )

        self.tools.register(

            name="time",

            description="Return current local datetime",

            category="utility",

            handler=self.time_tool.execute,

        )

        self.tools.register(

            name="python",

            description="Execute Python code",

            category="utility",

            handler=self.python_tool.execute,

        )

        loader = AgentLoader()

        loader.load(

            self.kernel,

            runtime=self,

            registry=self.agents,

            broker=self.broker,

        )

    def ask(

        self,

        prompt,

        schema=None,

    ):

        return self.ai.ask(

            prompt,

            schema=schema,

        )

    def tool(

        self,

        name,

        **kwargs,

    ):

        return self.tools.execute(

            name,

            **kwargs,

        )
