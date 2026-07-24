import bootstrap

from core.messaging.broker import MessageBroker
from core.routing.router import AgentRouter

from agents.supervisor.agent import SupervisorAgent
from agents.research.agent import ResearchAgent
from agents.creative.agent import CreativeAgent
from agents.qa.agent import QAAgent


broker = MessageBroker()

router = AgentRouter()

router.register(

    "AI",

    "Research"

)

supervisor = SupervisorAgent(

    runtime=None,

    broker=broker,

    router=router

)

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

supervisor.execute(

    "Buat AI Agent"

)

research.run()

creative.run()

result = qa.run()

print(result)

assert result["approved"]

print("Supervisor OK")

