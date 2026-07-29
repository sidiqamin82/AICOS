"""
Smart MockProvider
"""

import json


class MockProvider:

    def __init__(self, config=None):

        self.config = config or {}

        ai = self.config.get("ai", {})

        self.host = ai.get(
            "host",
            "http://localhost:11434"
        )

        self.model = ai.get(
            "model",
            "mock"
        )

        self.temperature = ai.get(
            "temperature",
            0.0
        )

        self.timeout = ai.get(
            "timeout",
            120
        )

    def chat(self, messages, tools=None):

        context = " ".join(
            (
                m.content
                if hasattr(m, "content")
                else str(m)
            )
            for m in (messages or [])
        ).lower()

        if (
            "score" in context
            or "retry" in context
            or "reviewer" in context
            or "evaluasi" in context
        ):

            return {
                "answer": json.dumps(
                    {
                        "success": True,
                        "score": 1.0,
                        "feedback": "Task completed successfully.",
                        "retry": False,
                        "corrected_prompt": None,
                        "corrected_args": None,
                    }
                ),
                "confidence": 100,
                "tool_call": None,
            }

        if '"agent"' in context:

            return {
                "answer": json.dumps(
                    {
                        "agent": "Research"
                    }
                ),
                "confidence": 100,
                "tool_call": None,
            }

        if (
            "break the goal" in context
            or "goal:" in context
            or "smaller tasks" in context
            or "return only json" in context
            or "list of smaller tasks" in context
            or "subtask" in context
            or "planner" in context
        ):

            return {
                "answer": json.dumps(
                    [
                        {
                            "id": 1,
                            "description": "Research topic"
                        },
                        {
                            "id": 2,
                            "description": "Write article"
                        },
                        {
                            "id": 3,
                            "description": "Review result"
                        }
                    ]
                ),
                "confidence": 100,
                "tool_call": None,
            }

        if (
            "time" in context
            or "jam" in context
            or "waktu" in context
        ):

            return {
                "answer": "08:00 WIB",
                "confidence": 100,
                "tool_call": None,
            }

        return {
            "answer": "Mock Response",
            "confidence": 100,
            "tool_call": None,
        }

    def ask(self, prompt):

        return self.chat([])