from collections import deque


class Mailbox:

    def __init__(self):

        self.queue = deque()

    def send(

        self,

        message

    ):

        self.queue.append(

            message

        )

    def receive(self):

        if not self.queue:

            return None

        return self.queue.popleft()

    def empty(self):

        return len(self.queue) == 0
