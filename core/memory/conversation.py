from core.messages.message import Message


class ConversationMemory:

    def __init__(

        self,

        max_messages=20

    ):

        self.max_messages = max_messages

        self.messages = []

    def add(

        self,

        role,

        content

    ):

        self.messages.append(

            Message(

                role=role,

                content=content

            )

        )

        if len(self.messages) > self.max_messages:

            self.messages = self.messages[-self.max_messages:]

    def extend(

        self,

        messages

    ):

        for message in messages:

            self.messages.append(message)

        if len(self.messages) > self.max_messages:

            self.messages = self.messages[-self.max_messages:]

    def clear(self):

        self.messages.clear()

    def history(self):

        return list(self.messages)

    def last(

        self,

        n=1

    ):

        return self.messages[-n:]

    def size(self):

        return len(self.messages)