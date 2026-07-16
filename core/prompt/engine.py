from core.prompt.builder import PromptBuilder


class PromptEngine:

    def __init__(

        self,

        runtime

    ):

        self.runtime = runtime

        self.builder = PromptBuilder(

            runtime

        )

    def ask(

        self,

        agent,

        context=None,

        **kwargs

    ):

        if context is None:

            context = self.runtime.context.build(

                agent=agent,

                **kwargs

            )

        prompt = self.builder.build(

            agent,

            context=context

        )

        return self.runtime.ai.ask(

            prompt

        )