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
            60
        )

    def _serialize_messages(self, messages):

        payload = []

        for message in messages:

            payload.append({

                "role": message.role,

                "content": message.content

            })

        return payload

    def _serialize_tools(self, tools):
        if not tools:
            return None

        payload = []

        for tool in tools:
            if "function" in tool:
                payload.append(tool)
                continue

            payload.append(
                {
                    "type": "function",
                    "function": {
                        "name": tool["name"],
                        "description": tool.get("description", ""),
                        "parameters": tool.get(
                            "parameters",
                            {
                                "type": "object",
                                "properties": {},
                                "required": [],
                            },
                        ),
                    },
                }
            )

        return payload


    def chat(

        self,

        messages,

        tools=None

    ):

        body = {

            "model": self.model,

            "messages": self._serialize_messages(

                messages

            ),

            "stream": False,

            "options": {

                "temperature": self.temperature

            }

        }

        serialized_tools = self._serialize_tools(

            tools

        )

        if serialized_tools:

            body["tools"] = serialized_tools

        response = requests.post(

            f"{self.host}/api/chat",

            json=body,

            timeout=self.timeout

        )

        response.raise_for_status()

        data = response.json()

        import json

        print("=" * 80)
        print(json.dumps(data, indent=2))
        print("=" * 80)


        message = data.get(

            "message",

            {}

        )

        tool_call = None

        tool_calls = message.get(

            "tool_calls"

        )

        if tool_calls:

            first = tool_calls[0]

            function = first.get(

                "function",

                {}

            )

            tool_call = {

                "name": function.get(

                    "name",

                    ""

                ),

                "arguments": function.get(

                    "arguments",

                    {}

                )

            }

        return {

            "answer": message.get(

                "content",

                ""

            ),

            "confidence": 100,

            "tool_call": tool_call,

            "raw": data

        }

    def ask(

        self,

        prompt,

        tools=None

    ):

        class Message:

            def __init__(

                self,

                content

            ):

                self.role = "user"

                self.content = content

        return self.chat(

            [

                Message(prompt)

            ],

            tools=tools

        )
