from agents.base_agent import BaseAgent


class PublishAgent(BaseAgent):

    name = "Publish"

    def __init__(self, runtime=None):

        super().__init__(runtime, self.name)

    def execute(self, payload):

        print()

        print("===== PUBLISH =====")

        print(payload)

        print()

        self.finish()
