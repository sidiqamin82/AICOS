from agents.base_agent import BaseAgent


class AnalyticsAgent(BaseAgent):

    name = "Analytics"

    def __init__(self, runtime=None):

        super().__init__(runtime, self.name)

    def execute(self, payload):

        print()

        print("===== ANALYTICS =====")

        print(payload)

        print()

        self.finish()
