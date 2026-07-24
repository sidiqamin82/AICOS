import bootstrap

from core.events.bus import EventBus


bus = EventBus()


def listener(event):

    print(

        event.name,

        event.payload

    )


bus.subscribe(

    "hello",

    listener

)

bus.emit(

    "hello",

    name="Sidiq",

    score=100

)

print(

    "Event Bus OK"

)

