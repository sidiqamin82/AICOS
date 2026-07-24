from agents.base_agent import BaseAgent


class LearningAgent(BaseAgent):

    def __init__(self, runtime=None):

        super().__init__(runtime, "Learning")

    @property
    def name(self):

        return "Learning"

    def run(self, task):

        payload = task

        print()

        print("===== LEARNING =====")

        print(payload)

        print()

        self.finish()
