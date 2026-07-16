class BaseAgent:

    def __init__(

        self,

        runtime,

        name

    ):

        self.runtime = runtime

        self.name = name

    def execute(

        self,

        payload

    ):

        raise NotImplementedError

    def finish(self):

        print()

        print("Task Completed")