from core.ai.provider import AIProvider


class MockProvider(AIProvider):

    def __init__(
        self,
        host="http://localhost:11434",
        model="mock",
        temperature=0.0,
        timeout=120,
    ):
        self.host = host
        self.model = model
        self.temperature = temperature
        self.timeout = timeout

    def generate(self, prompt):

        return {
            "answer": "Mock Response",
            "confidence": 100,
        }