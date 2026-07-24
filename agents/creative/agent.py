from core.agent.base import BaseAgent


class CreativeAgent(BaseAgent):

    @property
    def name(self):
        return "Creative"

    def run(self):

        msg = self.receive()

        context = msg.content

        research = context["artifacts"].get("research", {})

        facts = research.get("facts", [])

        context["artifacts"]["draft"] = {

            "title": context.get("goal", ""),

            "body": "\n".join(facts)

        }

        self.send(

            "Supervisor",

            context

        )

        return context["artifacts"]["draft"]

