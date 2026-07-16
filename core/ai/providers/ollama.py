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

        payload = []

        for message in messages:

            role = message.role

            if role not in (

                "system",

                "user",

                "assistant",

                "tool"

            ):

                role = "system"

            payload.append(

                {

                    "role": role,

                    "content": message.content

                }

            )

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

        return {

            "answer": data["message"]["content"],

            "confidence": 100

        }