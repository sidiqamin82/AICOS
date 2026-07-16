from core.ai.provider import AIProvider


class MockProvider(AIProvider):

    def generate(self, prompt):

        print()

        print("========== AI ==========")

        print(prompt)

        print("========================")

        return {

            "answer": "Mock Response",

            "confidence": 100

        }