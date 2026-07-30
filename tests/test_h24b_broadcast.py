import bootstrap

from core.collaboration.broadcast import BroadcastBus


events = []

bus = BroadcastBus()


def qa(payload):

    events.append(
        (
            "qa",
            payload["message"]
        )
    )


def creative(payload):

    events.append(
        (
            "creative",
            payload["message"]
        )
    )


bus.subscribe(
    "research_done",
    qa
)

bus.subscribe(
    "research_done",
    creative
)

bus.publish(
    "research_done",
    message="AI Agent selesai"
)

assert len(events) == 2

assert events[0][1] == "AI Agent selesai"

assert events[1][1] == "AI Agent selesai"

print("PASS")