import bootstrap

from core.messaging.broker import MessageBroker

from agents.research.agent import ResearchAgent
from agents.creative.agent import CreativeAgent
from agents.qa.agent import QAAgent


broker = MessageBroker()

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

research.run()

creative.run()

result = qa.run()

print(result)

assert result["approved"]

print("Collaborative Workflow OK")

