from collections import defaultdict, deque


class EventBus:

    def __init__(self):

        self._subscribers = defaultdict(list)

        self._queue = deque()

    def subscribe(

        self,

        event_type,

        handler,

    ):

        self._subscribers[event_type].append(

            handler

        )

    def unsubscribe(

        self,

        event_type,

        handler,

    ):

        handlers = self._subscribers.get(

            event_type,

            []

        )

        if handler in handlers:

            handlers.remove(handler)

    def publish(

        self,

        event,

    ):

        self._queue.append(

            event

        )

    def dispatch(self):

        results = []

        while self._queue:

            event = self._queue.popleft()

            handlers = self._subscribers.get(

                event.type,

                []

            )

            for handler in handlers:

                results.append(

                    handler(event)

                )

        return results

    def pending(self):

        return len(

            self._queue

        )

    def subscribers(

        self,

        event_type,

    ):

        return list(

            self._subscribers.get(

                event_type,

                []

            )

        )

    # Backward-compatible: publish + immediately dispatch (old emit() behavior)
    def emit(self, event_name, **payload):

        from core.events import Event

        self.publish(

            Event(

                type=event_name,

                payload=payload,

                source=self.__class__.__name__,

            )

        )

        return self.dispatch()
