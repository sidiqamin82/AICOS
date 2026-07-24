import bootstrap

from core.messaging.mailbox import Mailbox
from core.messaging.message import AgentMessage


box = Mailbox()

box.send(

    AgentMessage(

        "Research",

        "Creative",

        {

            "topic": "AI"

        }

    )

)

msg = box.receive()

print(msg.content)

assert msg.content["topic"] == "AI"

assert box.empty()

print("Mailbox OK")
