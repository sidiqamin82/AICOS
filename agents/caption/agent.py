from agents.base_agent import BaseAgent


class CaptionAgent(BaseAgent):

    name = "Caption"

    def __init__(self, runtime=None):

        super().__init__(runtime, self.name)

    def execute(self, payload):

        print()

        print("===== CAPTION =====")

        print(payload)

        print()

        self.finish()
