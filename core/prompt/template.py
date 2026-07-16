from pathlib import Path


class PromptTemplate:

    def __init__(self):

        self.root = Path("prompts")

    def get(self, agent):

        filename = self.root / f"{agent.lower()}.md"

        if not filename.exists():

            raise FileNotFoundError(
                f"Prompt template not found: {filename}"
            )

        return filename.read_text(
            encoding="utf-8"
        )