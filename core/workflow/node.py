class WorkflowNode:

    def __init__(

        self,

        agent,

        action="execute"

    ):

        self.agent = agent

        self.action = action

        self.dependencies = []

    def depends_on(self, agent):

        self.dependencies.append(agent)

        return self
    