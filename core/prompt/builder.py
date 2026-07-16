class PromptBuilder:

    def __init__(

        self,

        runtime

    ):

        self.runtime = runtime

    def build(

        self,

        agent,

        context

    ):

        prompt = ""

        prompt += f"Agent : {agent}\n\n"

        if context.task:

            prompt += (

                f"Task : {context.task}\n\n"

            )

        if context.user:

            prompt += (

                f"User : {context.user}\n\n"

            )

        if context.project:

            prompt += (

                f"Project : {context.project}\n\n"

            )

        if context.working_memory:

            prompt += "Working Memory\n"

            for item in context.working_memory:

                prompt += f"- {item}\n"

            prompt += "\n"

        if context.session_memory:

            prompt += "Session Memory\n"

            for item in context.session_memory:

                prompt += f"- {item}\n"

            prompt += "\n"

        if context.project_memory:

            prompt += "Project Memory\n"

            for item in context.project_memory:

                prompt += f"- {item}\n"

            prompt += "\n"

        if context.knowledge_memory:

            prompt += "Knowledge Memory\n"

            for item in context.knowledge_memory:

                prompt += f"- {item}\n"

            prompt += "\n"

        return prompt