import json


class AIRouter:

    def __init__(

        self,

        ai,

        agents

    ):

        self.ai = ai

        self.agents = agents

    def route(

        self,

        goal

    ):

        prompt = f"""
Goal:

{goal}

Available agents:

{", ".join(self.agents)}

Return ONLY JSON:

{{
    "agent": "<agent>"
}}
"""

        response = self.ai.ask(

            prompt

        )

        data = json.loads(

            response.answer

        )

        return data["agent"]

