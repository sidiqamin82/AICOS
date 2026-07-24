from agents.base_agent import BaseAgent


class AnalyticsAgent(BaseAgent):

    def __init__(self, runtime=None):

        super().__init__(runtime, "Analytics")

    @property
    def name(self):

        return "Analytics"

    def run(self, task):

        payload = task

        print()

        print("===== ANALYTICS =====")

        print(payload)

        print()

        self.finish()
