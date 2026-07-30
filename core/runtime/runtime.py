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

class Runtime:

    def __init__(self):

        self.config = load_config()

        self.kernel = Kernel()

        self.memory = MemoryManager()

        self.context = ContextEngine(

            self.memory

        )

        self.tools = ToolManager()

        self.broadcast = BroadcastBus()
            
        self.request = RequestBus()

        self.consensus = Consensus()

        self.swarm = SwarmExecutor()

        self.ai = AIEngine(

            self.config,

            tools=self.tools,

            memory=self.memory

        )

        self.memory.attach_ai(

            self.ai

        )

        self.broker = MessageBroker()

        self.agents = AgentRegistry()

        self.orchestrator = Orchestrator(

            self.agents,

            broker=self.broker

        )

        self.workspace = SharedWorkspace()

        self.planner = PlannerExecutor(

            self

        )

        loader = AgentLoader()

        loader.load(

            self.kernel,

            runtime=self,

            registry=self.agents,

            broker=self.broker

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
