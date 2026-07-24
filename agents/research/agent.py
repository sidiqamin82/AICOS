from core.agent.base import BaseAgent


class ResearchAgent(BaseAgent):

    @property
    def name(self):
        return "Research"

    def run(self):

        msg = self.receive()

        context = msg.content

        context["artifacts"]["research"] = {

            "facts": [

                "Planning",

                "Memory",

                "Tools"

            ]

        }

        self.send(

            "Supervisor",

            context

        )

        return "Research Done"


