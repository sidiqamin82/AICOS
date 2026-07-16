from agents.base_agent import BaseAgent


class QAAgent(BaseAgent):

    name = "QA"

    def __init__(self, runtime=None):

        super().__init__(runtime, self.name)

    def execute(self, payload):

        print()

        print("===== QA =====")

        print(payload)

        print()

        self.finish()
