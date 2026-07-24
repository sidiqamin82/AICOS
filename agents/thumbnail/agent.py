from agents.base_agent import BaseAgent


class ThumbnailAgent(BaseAgent):

    def __init__(self, runtime=None):

        super().__init__(runtime, "Thumbnail")

    @property
    def name(self):

        return "Thumbnail"

    def run(self, task):

        payload = task

        print()

        print("===== THUMBNAIL =====")

        print(payload)

        print()

        self.finish()
