from typing import Any


class Task:

    def __init__(

        self,

        id,

        description,

        tool=None,

        agent=None,

        args=None,

        depends=None

    ):

        self.id = id

        self.description = description

        self.tool = tool

        self.agent = agent

        self.args = args or {}

        self.depends = depends or []

        self.status = "pending"

        self.result = None

        self.error = None

        self.retry = 0

        self.max_retry = 3

        self.reviewed = False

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

    def ready(

        self,

        completed

    ):

        return all(

            dep in completed

            for dep in self.depends

        )

    @property
    def finished(self):

        return self.status in (

            "completed",

            "failed"

        )

    def to_dict(self):

        review = getattr(

            self,

            "review",

            None

        )

        if review is not None:

            review = review.to_dict()

        return {

            "id": self.id,

            "description": self.description,

            "agent": self.agent,

            "tool": self.tool,

            "args": self.args,

            "depends": self.depends,

            "status": self.status,

            "result": self.result,

            "error": self.error,

            "retry": self.retry,

            "max_retry": self.max_retry,

            "review": review

        }
