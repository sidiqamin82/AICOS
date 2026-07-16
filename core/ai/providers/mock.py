from core.ai.providers.base import BaseProvider


class MockProvider(BaseProvider):

    def chat(self, messages):

        return {

            "answer": "Mock response",

            "confidence": 100,

            "tool_call": None

        }

    def ask(self, prompt):

        return self.chat([])