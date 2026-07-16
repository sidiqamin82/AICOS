from agents.base_agent import BaseAgent


class LearningAgent(BaseAgent):

    name = "Learning"

    def __init__(self, runtime=None):

        super().__init__(runtime, self.name)

    def execute(self, payload):

        print()

        print("===== LEARNING =====")

        print(payload)

        print()

        self.finish()
