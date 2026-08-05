import bootstrap

from core.events import Event, EventBus


bus = EventBus()


def listener(event):

    print(

        event.type,

        event.payload

    )


bus.subscribe(

    "hello",

    listener

)

bus.publish(

    Event(

        type="hello",

        payload={

            "name": "Sidiq",

            "score": 100,

        },

    )

)

print(

    "Event Bus OK"

)
