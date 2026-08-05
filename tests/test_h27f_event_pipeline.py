from core.events import Event
from core.events import EventBus

print()

print("========== H27F Autonomous Event Pipeline ==========")

bus = EventBus()

history = []


def workflow(event):

    history.append(

        event.type

    )

    if event.type == "task.completed":

        bus.publish(

            Event(

                type="task.review",

                payload=event.payload,

                source="Workflow",

            )

        )


def qa(event):

    history.append(

        event.type

    )


bus.subscribe(

    "task.completed",

    workflow,

)

bus.subscribe(

    "task.review",

    qa,

)

bus.publish(

    Event(

        type="task.completed",

        payload={

            "task": "Research"

        },

        source="Research",

    )

)

bus.dispatch()

assert history == [

    "task.completed",

    "task.review",

]

print(history)

print("PASS")
