import requests

from core.ai.providers.base import BaseProvider


class OllamaProvider(BaseProvider):

    def __init__(self, config):

        self.host = config.get(
            "host",
            "http://localhost:11434"
        ).rstrip("/")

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

        payload = []

        for message in messages:

            payload.append({

                "role": message.role,

                "content": message.content

            })

        response = requests.post(

            f"{self.host}/api/chat",

            json={

                "model": self.model,

                "messages": payload,

                "stream": False,

                "options": {

                    "temperature": self.temperature

                }

            },

            timeout=self.timeout

        )

        response.raise_for_status()

        data = response.json()

        message = data.get(
            "message",
            {}
        )

        return {

            "answer": message.get(
                "content",
                ""
            ),

            "confidence": 100,

            "tool_call": None

        }

    def ask(self, prompt):

        class Message:

            def __init__(self, content):

                self.role = "user"

                self.content = content

        return self.chat(

            [

                Message(prompt)

            ]

        )