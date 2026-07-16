from agents.base_agent import BaseAgent


class EditingAgent(BaseAgent):

    name = "Editing"

    def __init__(self, runtime=None):

        super().__init__(runtime, self.name)

    def execute(self, payload):

        print()

        print("===== EDITING =====")

        print(payload)

        print()

        self.finish()
