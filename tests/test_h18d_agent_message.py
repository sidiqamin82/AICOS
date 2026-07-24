import bootstrap

from core.messaging.broker import MessageBroker
from core.agent.base import BaseAgent


class ResearchAgent(BaseAgent):

    @property
    def name(self):
        return "Research"

    def run(self, task):
        pass


class CreativeAgent(BaseAgent):

    @property
    def name(self):
        return "Creative"

    def run(self, task):
        pass


broker = MessageBroker()

research = ResearchAgent(
    None,
    broker
)

creative = CreativeAgent(
    None,
    broker
)

research.send(
    "Creative",
    {
        "topic": "AI"
    }
)

msg = creative.receive()

print(msg)

assert msg.sender == "Research"
assert msg.receiver == "Creative"
assert msg.content["topic"] == "AI"

print("Agent Messaging OK")

