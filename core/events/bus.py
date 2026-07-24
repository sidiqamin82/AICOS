from collections import defaultdict

from core.events.event import Event


class EventBus:

    def __init__(self):

        self.listeners = defaultdict(list)

    def subscribe(

        self,

        name,

        callback

    ):

        self.listeners[name].append(

            callback

        )

    def emit(

        self,

        event_name,

        **payload

    ):

        event = Event(

            name=event_name,

            payload=payload

        )

        for callback in self.listeners[event_name]:

            callback(

                event

            )

        # Wildcard "*" listeners get all events
        for callback in self.listeners.get("*", []):

            callback(

                event

            )

