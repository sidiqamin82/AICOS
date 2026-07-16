from agents.base_agent import BaseAgent


class ThumbnailAgent(BaseAgent):

    name = "Thumbnail"

    def __init__(self, runtime=None):

        super().__init__(runtime, self.name)

    def execute(self, payload):

        print()

        print("===== THUMBNAIL =====")

        print(payload)

        print()

        self.finish()
