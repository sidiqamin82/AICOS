from agents.base_agent import BaseAgent


class PublishAgent(BaseAgent):

    def __init__(self, runtime=None):

        super().__init__(runtime, "Publish")

    @property
    def name(self):

        return "Publish"

    def run(self, task):

        payload = task

        print()

        print("===== PUBLISH =====")

        print(payload)

        print()

        self.finish()
