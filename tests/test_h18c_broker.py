import bootstrap

from core.messaging.broker import MessageBroker


broker = MessageBroker()

broker.send(

    "Research",

    "Creative",

    {

        "topic": "AI"

    }

)

msg = broker.receive(

    "Creative"

)

print(msg)

assert msg.sender == "Research"

assert msg.receiver == "Creative"

assert msg.content["topic"] == "AI"

print("Broker OK")
