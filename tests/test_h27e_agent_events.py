from core.runtime.runtime import Runtime

print()

print("========== H27E Agent Events ==========")

runtime = Runtime()

received = []


def logger(event):

    received.append(

        (

            event.type,

            event.source,

        )

    )


runtime.events.subscribe(

    "task.started",

    logger,

)

runtime.events.subscribe(

    "task.completed",

    logger,

)


class DummyAgent:

    name = "Research"

    runtime = runtime

    def emit(

        self,

        event_type,

        **payload,

    ):

        from core.events import Event

        self.runtime.events.publish(

            Event(

                type=event_type,

                payload=payload,

                source=self.name,

            )

        )


agent = DummyAgent()

agent.emit(

    "task.started"

)

agent.emit(

    "task.completed"

)

runtime.events.dispatch()

assert received == [

    (

        "task.started",

        "Research",

    ),

    (

        "task.completed",

        "Research",

    ),

]

print(received)

print("PASS")
