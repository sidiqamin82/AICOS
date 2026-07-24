import json

from core.reflection.review import ReviewResult


class ReflectionEngine:

    def __init__(

        self,

        ai

    ):

        self.ai = ai

    def review(

        self,

        prompt,

        task,

        result

    ):

        instruction = f"""
Kamu adalah AI Reviewer.

Evaluasi task berikut.

Jika task sudah benar:

retry=false

Jika task salah:

retry=true

Isi corrected_prompt dengan task yang sudah diperbaiki.

Jika parameter tool salah,
isi corrected_args.

Balas HANYA JSON.

{{
    "success": true,
    "score": 0.95,
    "feedback": "...",
    "retry": false,
    "corrected_prompt": null,
    "corrected_args": null
}}

Prompt:

{prompt}

Task:

{task}

Result:

{result}
"""

        response = self.ai.ask(

            instruction

        )

        try:

            data = json.loads(

                response.answer

            )

        except Exception:

            return ReviewResult(

                success=True,

                score=1.0,

                feedback=response.answer,

                retry=False

            )

        return ReviewResult(

            success=data.get(

                "success",

                True

            ),

            score=data.get(

                "score",

                1.0

            ),

            feedback=data.get(

                "feedback",

                ""

            ),

            retry=data.get(

                "retry",

                False

            ),

            corrected_prompt=data.get(

                "corrected_prompt"

            ),

            corrected_args=data.get(

                "corrected_args"

            )

        )
