from core.workflow.builder import WorkflowBuilder
from core.workflow.runner import WorkflowRunner


class WorkflowAutomation:

    def __init__(self):

        self.builder = WorkflowBuilder()

    def node(self, name):

        self.builder.node(name)

        return self

    def connect(self, source, target):

        self.builder.connect(source, target)

        return self

    def run(self, context=None):

        runner = WorkflowRunner(

            self.builder

        )

        return runner.run(

            context or {}

        )
