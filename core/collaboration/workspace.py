from threading import RLock
from copy import deepcopy


class SharedWorkspace:
    """
    Shared memory accessible by all agents.

    Example:

        workspace.write("research", {...})

        workspace.read("research")
    """

    def __init__(self):
        self._lock = RLock()
        self._data = {}

    def write(self, key, value):

        with self._lock:

            self._data[key] = deepcopy(value)

    def read(self, key, default=None):

        with self._lock:

            if key not in self._data:
                return default

            return deepcopy(self._data[key])

    def exists(self, key):

        with self._lock:

            return key in self._data

    def delete(self, key):

        with self._lock:

            self._data.pop(key, None)

    def keys(self):

        with self._lock:

            return list(self._data.keys())

    def clear(self):

        with self._lock:

            self._data.clear()

    def snapshot(self):

        with self._lock:

            return deepcopy(self._data)

