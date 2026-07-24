from core.agent.base import BaseAgent as CoreBaseAgent


class BaseAgent(CoreBaseAgent):

    def __init__(

        self,

        runtime=None,

        name=None,

        broker=None

    ):

        super().__init__(

            runtime,

            broker=broker

        )

        self._name = name

    @property
    def name(self):

        return self._name

    def run(

        self,

        task

    ):

        raise NotImplementedError

    def finish(self):

        print()

        print("Task Completed")
