from collections import deque


class TaskQueue:

    def __init__(self):

        self._queue = deque()

    def push(self, task):

        self._queue.append(task)

    def pop(self):

        if not self._queue:

            return None

        return self._queue.popleft()

    def peek(self):

        if not self._queue:

            return None

        return self._queue[0]

    def empty(self):

        return len(self._queue) == 0

    def size(self):

        return len(self._queue)

    def clear(self):

        self._queue.clear()

    def __len__(self):

        return len(self._queue)

    def __iter__(self):

        return iter(self._queue)