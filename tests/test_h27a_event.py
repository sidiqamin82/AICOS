from core.events import Event

print()

print("========== H27A Event ==========")

event = Event(

    type="agent.completed",

    payload={

        "agent": "Research"

    },

    source="Research",

)

assert event.type == "agent.completed"

assert event.payload["agent"] == "Research"

assert event.source == "Research"

print(event)

print("PASS")
