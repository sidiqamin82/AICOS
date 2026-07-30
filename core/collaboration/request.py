from threading import RLock


class RequestBus:

    def __init__(self):

        self._lock = RLock()

        self._handlers = {}

    def register(
        self,
        name,
        callback,
    ):

        with self._lock:

            self._handlers[name] = callback

    def ask(
        self,
        target,
        message,
    ):

        with self._lock:

            handler = self._handlers.get(target)

        if handler is None:

            raise ValueError(
                f"Unknown agent: {target}"
            )

        return handler(message)