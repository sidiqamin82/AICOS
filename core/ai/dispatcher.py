from core.ai.response import AIResponse
from core.ai.toolcall import ToolCall


class AIDispatcher:

    def dispatch(self, provider_result):

        tool = None

        payload = provider_result.get("tool_call")

        if isinstance(payload, dict):

            tool = ToolCall(

                name=payload.get("name", ""),

                arguments=payload.get(
                    "arguments",
                    {}
                )

            )

        return AIResponse(

            answer=provider_result.get(
                "answer",
                ""
            ),

            confidence=provider_result.get(
                "confidence",
                100
            ),

            tool_call=tool,

            raw=provider_result

        )