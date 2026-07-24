import json

from core.decomposition.decomposer import SubTask


class AIGoalDecomposer:

    def __init__(

        self,

        ai

    ):

        self.ai = ai

    def decompose(

        self,

        goal: str

    ):

        prompt = f"""
Goal:

{goal}

Break the goal into a list of smaller tasks.

Return ONLY JSON:

[

    {{

        "id": 1,

        "description": "<task description>"

    }}

]
"""

        response = self.ai.ask(

            prompt

        )

        data = json.loads(

            response.answer

        )

        return [

            SubTask(

                item["id"],

                item["description"]

            )

            for item in data

        ]

