from core.agent.base import BaseAgent


class SupervisorAgent(BaseAgent):

    def __init__(

        self,

        runtime=None,

        broker=None,

        router=None,

        agents=None

    ):

        super().__init__(

            runtime,

            broker=broker

        )

        self.router = router

        self.agents = agents or {}

    @property
    def name(self):
        return "Supervisor"

    def run(self, task):

        goal = task if isinstance(task, str) else getattr(task, "description", str(task))

        context = {

            "goal": goal,

            "history": [],

            "artifacts": {},

            "approved": False

        }

        if self.router is None:

            raise RuntimeError(

                "Router not attached."

            )

        while True:

            agent_name = self.router.route(

                context["goal"]

            )

            if agent_name is None:

                break

            self.send(

                agent_name,

                context

            )

            agent = self.agents.get(agent_name)

            if agent:

                agent.run(context)

            result = self.receive()

            received_content = result.content if hasattr(

                result,

                "content"

            ) else result

            context = received_content

            context.setdefault("history", []).append(result)

            if self.finished(context):

                return context

    def finished(self, context):

        return context.get("approved", False) is True

    def execute(self, task):

        if self.router is None:

            raise RuntimeError(

                "Router not attached."

            )

        goal = task.description if hasattr(

            task,

            "description"

        ) else task

        agent = self.router.route(goal)

        if agent is None:

            raise RuntimeError(

                f"No suitable agent for: {goal}"

            )

        self.send(

            agent,

            {

                "goal": goal

            }

        )

        return f"Delegated to {agent}"

