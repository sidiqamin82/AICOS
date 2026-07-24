from agents.base_agent import BaseAgent


class CaptionAgent(BaseAgent):

    def __init__(self, runtime=None):

        super().__init__(runtime, "Caption")

    @property
    def name(self):

        return "Caption"

    def run(self, task):

        payload = task

        print()

        print("===== CAPTION =====")

        print(payload)

        print()

        self.finish()
