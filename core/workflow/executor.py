class WorkflowExecutor:

    def __init__(self):

        self.completed = set()

    def ready(self, node):

        if not node.dependencies:

            return True

        for dependency in node.dependencies:

            if dependency not in self.completed:

                return False

        return True

    def complete(self, node):

        self.completed.add(node.agent)