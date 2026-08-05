from core.events import Event
from core.events import EventBus

print()

print("========== H27C Publish Subscribe ==========")

bus = EventBus()

received = []


def agent_a(event):

    received.append(

        "A"

    )


def agent_b(event):

    received.append(

        "B"

    )


def agent_c(event):

    received.append(

        "C"

    )


bus.subscribe(

    "task.done",

    agent_a,

)

bus.subscribe(

    "task.done",

    agent_b,

)

bus.subscribe(

    "task.done",

    agent_c,

)

bus.publish(

    Event(

        type="task.done",

        payload={

            "task": "Research"

        },

    )

)

bus.dispatch()

assert received == [

    "A",

    "B",

    "C",

]

print(received)

print("PASS")
