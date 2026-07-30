from collections import defaultdict
from threading import RLock


class BroadcastBus:

    def __init__(self):

        self._lock = RLock()

        self._listeners = defaultdict(list)

    def subscribe(self, event, callback):

        with self._lock:

            self._listeners[event].append(callback)

    def publish(self, event, **payload):

        with self._lock:

            listeners = list(
                self._listeners.get(event, [])
            )

        for callback in listeners:

            callback(payload)