import requests

from core.ai.providers.base import BaseProvider


class OllamaProvider(BaseProvider):

    def __init__(self, config):

        self.host = config.get(
            "host",
            "http://localhost:11434"
        )

        self.model = config.get(
            "model",
            "qwen2.5:7b"
        )

        self.temperature = config.get(
            "temperature",
            0.7
        )

        self.timeout = config.get(
            "timeout",
            300
        )

    def chat(self, messages):

        prompt = ""

        for message in messages:

            prompt += f"[{message.role.upper()}]\n"
            prompt += message.content
            prompt += "\n\n"

        response = requests.post(

            f"{self.host}/api/generate",

            json={

                "model": self.model,

                "prompt": prompt,

                "stream": False,

                "options": {

                    "temperature": self.temperature

                }

            },

            timeout=self.timeout

        )

        response.raise_for_status()

        data = response.json()

        return {

            "answer": data.get(
                "response",
                ""
            ),

            "confidence": 100,

            "tool_call": None

        }

    def ask(self, prompt):

        class _Message:

            def __init__(self, content):

                self.role = "user"
                self.content = content

        return self.chat([_Message(prompt)])