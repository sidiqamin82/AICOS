from core.messages.message import Message


class MessageBuilder:

    def __init__(self):

        self._messages = []

    def system(self, text):

        self._messages.append(

            Message(

                role="system",

                content=text

            )

        )

        return self

    def user(self, text):

        self._messages.append(

            Message(

                role="user",

                content=text

            )

        )

        return self

    def assistant(self, text):

        self._messages.append(

            Message(

                role="assistant",

                content=text

            )

        )

        return self

    def tool(self, text):

        self._messages.append(

            Message(

                role="tool",

                content=text

            )

        )

        return self

    def memory(self, text):

        self._messages.append(

            Message(

                role="memory",

                content=text

            )

        )

        return self

    def extend(self, messages):

        self._messages.extend(

            messages

        )

        return self

    def clear(self):

        self._messages.clear()

        return self

    def build(self):

        return list(

            self._messages

        )