from core.context.context import Context


class ContextBuilder:

    def __init__(self, runtime):

        self.runtime = runtime

    def build(

        self,

        agent,

        user=None,

        project=None,

        task=None,

        metadata=None

    ):

        memory = self.runtime.memory

        return Context(

            agent=agent,

            user=user,

            project=project,

            task=task,

            working_memory=list(

                memory.working.all()

            ),

            session_memory=list(

                memory.session.all()

            ),

            project_memory=list(

                memory.project.all()

            ),

            knowledge_memory=list(

                memory.knowledge.all()

            ),

            metadata=metadata or {}

        )