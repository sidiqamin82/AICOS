class MemoryInjector:

    def __init__(

        self,

        runtime

    ):

        self.runtime = runtime

    def inject(

        self,

        context

    ):

        context["working_memory"] = (

            self.runtime.memory.working.data

        )

        context["knowledge"] = (

            self.runtime.memory.knowledge.knowledge

        )

        return context