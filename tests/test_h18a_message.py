import bootstrap

from core.messaging.message import AgentMessage


msg = AgentMessage(

    sender="Research",

    receiver="Creative",

    content={

        "topic": "AI Agents"

    }

)

print(msg)

assert msg.sender == "Research"

assert msg.receiver == "Creative"

assert msg.content["topic"] == "AI Agents"

print("AgentMessage OK")
