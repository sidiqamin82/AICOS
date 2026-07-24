from agents.base_agent import BaseAgent


class EditingAgent(BaseAgent):

    def __init__(self, runtime=None):

        super().__init__(runtime, "Editing")

    @property
    def name(self):

        return "Editing"

    def run(self, task):

        payload = task

        print()

        print("===== EDITING =====")

        print(payload)

        print()

        self.finish()
