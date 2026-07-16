from core.ai.providers.base import BaseProvider


class MockProvider(BaseProvider):

    def __init__(

        self,

        config=None

    ):

        self.config = config or {}

    def chat(

        self,

        messages

    ):

        print()

        print("========== MESSAGES ==========")

        print()

        for message in messages:

            print(

                f"[{message.role.upper()}]"

            )

            print(

                message.content

            )

            print()

        return {

            "answer": """
{
    "trend":"Storytelling",
    "hook":"3 Detik Pertama",
    "confidence":95
}
""",

            "confidence":100

        }