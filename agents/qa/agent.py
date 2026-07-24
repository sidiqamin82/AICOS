from core.agent.base import BaseAgent


class QAAgent(BaseAgent):

    @property
    def name(self):
        return "QA"

    def run(self):

        msg = self.receive()

        context = msg.content

        context["approved"] = True

        self.send(

            "Supervisor",

            context

        )

        return context

