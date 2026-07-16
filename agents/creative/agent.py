from agents.base_agent import BaseAgent


class CreativeAgent(BaseAgent):

    name = "Creative"

    def __init__(self, runtime):

        super().__init__(runtime, self.name)

    def execute(self, payload):

        print()

        print("===== CREATIVE =====")

        print(payload)

        print()

        self.finish()