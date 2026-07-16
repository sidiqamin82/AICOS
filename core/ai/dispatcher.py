from core.ai.response import AIResponse
from core.ai.toolcall import ToolCall


class AIDispatcher:

    def dispatch(self, provider_result):

        tool = None

        if "tool_call" in provider_result:

            call = provider_result["tool_call"]

            tool = ToolCall(

                name=call.get("name"),

                arguments=call.get(
                    "arguments",
                    {}
                )

            )

        return AIResponse(

            answer=provider_result.get(
                "answer",
                ""
            ),

            tool_call=tool,

            confidence=provider_result.get(
                "confidence",
                100
            )

        )