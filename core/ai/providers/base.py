from core.messages.builder import MessageBuilder


class BaseProvider:

    def chat(

        self,

        messages

    ):

        raise NotImplementedError(

            "Provider must implement chat()."

        )

    def ask(

        self,

        prompt

    ):

        messages = (

            MessageBuilder()

            .user(

                prompt

            )

            .build()

        )

        return self.chat(

            messages

        )