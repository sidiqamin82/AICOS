from dataclasses import dataclass, field
from typing import Any


@dataclass
class Task:

    id: int

    description: str

    agent: str | None = None

    tool: str | None = None

    args: dict = field(default_factory=dict)

    status: str = "pending"

    result: Any = None

    error: str | None = None

    def start(self):

        self.status = "running"

    def complete(

        self,

        result

    ):

        self.status = "completed"

        self.result = result

    def fail(

        self,

        error

    ):

        self.status = "failed"

        self.error = str(error)

    @property
    def finished(self):

        return self.status in (

            "completed",

            "failed"

        )

    def to_dict(self):

        return {

            "id": self.id,

            "description": self.description,

            "agent": self.agent,

            "tool": self.tool,

            "args": self.args,

            "status": self.status,

            "result": self.result,

            "error": self.error

        }