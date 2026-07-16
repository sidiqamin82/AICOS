from core.ai.response import AIResponse


class AIDispatcher:

    def dispatch(

        self,

        provider_result

    ):

        return AIResponse(

            answer=provider_result.get(

                "answer",

                ""

            ),

            confidence=provider_result.get(

                "confidence",

                100

            )

        )