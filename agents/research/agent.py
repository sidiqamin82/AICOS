from agents.base_agent import BaseAgent


class ResearchAgent(BaseAgent):

    name = "Research"

    def __init__(self, runtime):

        super().__init__(runtime, self.name)

    def execute(self, payload):

        print()

        print("===== RESEARCH =====")

        print(payload)

        print()

        self.finish()