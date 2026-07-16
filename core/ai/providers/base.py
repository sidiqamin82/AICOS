class BaseProvider:

    def chat(
        self,
        messages
    ):
        raise NotImplementedError()

    def ask(
        self,
        prompt
    ):
        raise NotImplementedError()