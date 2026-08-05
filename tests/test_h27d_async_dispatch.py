from core.events import Event
from core.events import EventBus

print()

print("========== H27D Async Dispatch ==========")

bus = EventBus()

history = []


def worker(event):

    history.append(

        event.payload["value"]

    )


bus.subscribe(

    "number",

    worker,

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

assert bus.pending() == 2

assert history == []

bus.dispatch()

assert history == [

    1,

    2,

]

assert bus.pending() == 0

print(history)

print("PASS")
