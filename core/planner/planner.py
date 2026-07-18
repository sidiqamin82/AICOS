from core.planner.queue import TaskQueue


class Planner:

    def __init__(self):

        self.queue = TaskQueue()

    def add(self, task):

        self.queue.push(task)

    def next(self):

        return self.queue.pop()

    def has_task(self):

        return not self.queue.empty()

    def pending(self):

        return list(self.queue)

    def clear(self):

        self.queue.clear()