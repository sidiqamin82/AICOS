from core.agent.base import BaseAgent


class CreativeAgent(BaseAgent):

    @property
    def name(self):
        return "Creative"

    def run(self, task=None):

        # Mode 1: dipanggil orchestrator (delegation)
        if task is not None:

            if hasattr(task, "description"):
                context = {
                    "goal": task.description,
                    "task": task,
                    "artifacts": {}
                }
            elif isinstance(task, dict):
                context = task
                context.setdefault("artifacts", {})
            else:
                context = {
                    "goal": str(task),
                    "artifacts": {}
                }

        # Mode 2: dipanggil broker (messaging)
        else:

            msg = self.receive()

            if msg is None:
                raise RuntimeError(
                    "CreativeAgent: no message available."
                )

            context = msg.content

            context.setdefault("artifacts", {})

        research = context["artifacts"].get("research", {})

        facts = research.get("facts", [])

        context["artifacts"]["draft"] = {

            "title": context.get("goal", ""),

            "body": "\n".join(facts)

        }

        # hanya kirim bila broker memang ada
        if self.broker is not None:
            self.send(
                "Supervisor",
                context
            )

        return context["artifacts"]["draft"]

