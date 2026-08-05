from core.events import Event
from core.events import EventBus

print()

print("========== H27B Event Bus ==========")

bus = EventBus()

history = []


def listener(event):

    history.append(

        event.payload["value"]

    )

    return "ok"


bus.subscribe(

    "number",

    listener,

)

bus.publish(

    Event(

        type="number",

        payload={

            "value": 1

        },

    )

)

bus.publish(

    Event(

        type="number",

        payload={

            "value": 2

        },

    )

)

bus.dispatch()

assert history == [

    1,

    2,

]

assert len(

    bus.subscribers(

        "number"

    )

) == 1

print(history)

print("PASS")
