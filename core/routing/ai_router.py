import json
import re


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

        data = self._extract_json(

            response.answer

        )

        return data["agent"]

    def _extract_json(self, text: str) -> dict:
        """Extract JSON from text that may have non-JSON prefixes."""
        # Try direct parse first
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            pass

        # Find first curly brace
        brace_idx = text.find("{")
        if brace_idx >= 0:
            try:
                return json.loads(text[brace_idx:])
            except json.JSONDecodeError:
                pass

        # Find JSON using regex
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group())
            except json.JSONDecodeError:
                pass

        raise ValueError(f"Cannot extract JSON from: {text[:200]}")
