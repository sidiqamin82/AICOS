"""Test H19D: Supervisor Control Loop with shared context."""

import sys
import os

sys.path.insert(
    0,
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)

import bootstrap

from core.messaging.broker import MessageBroker

from agents.supervisor.agent import SupervisorAgent
from agents.research.agent import ResearchAgent
from agents.creative.agent import CreativeAgent
from agents.qa.agent import QAAgent


class SequentialRouter:
    """Simple router that returns next agent based on context state."""

    def __init__(self):

        self.pipeline = [
            "Research",
            "Creative",
            "QA"
        ]

        self.index = 0

    def route(self, context):

        if self.index >= len(self.pipeline):
            return None

        agent = self.pipeline[self.index]
        self.index += 1
        return agent


broker = MessageBroker()

router = SequentialRouter()

agents = {}

research = ResearchAgent(
    runtime=None,
    broker=broker
)

creative = CreativeAgent(
    runtime=None,
    broker=broker
)

qa = QAAgent(
    runtime=None,
    broker=broker
)

agents["Research"] = research
agents["Creative"] = creative
agents["QA"] = qa

supervisor = SupervisorAgent(
    runtime=None,
    broker=broker,
    router=router,
    agents=agents
)

context = supervisor.run(
    "Buat artikel AI Agent"
)

assert context["approved"], (
    "Context should be approved"
)

assert "research" in context["artifacts"], (
    "Research artifacts missing"
)

assert "draft" in context["artifacts"], (
    "Draft artifacts missing"
)

print("Supervisor Loop OK")

