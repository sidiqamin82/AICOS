import bootstrap

from core.base_agent import BaseAgent
from core.task import Task
from core.workflow import Workflow
from core.router import Router

from core.base_agent import BaseAgent
from core.task import Task
from core.workflow import Workflow
from core.router import Router


class TestAgent(BaseAgent):

    def __init__(self):

        super().__init__("Test Agent", "tester")

    def execute(self, task):

        self.log(task.name)


router = Router()

agent = TestAgent()

router.register(agent)

workflow = Workflow("Framework Test")

workflow.add(Task("Task Pertama"))

workflow.add(Task("Task Kedua"))

workflow.run()

router.get("tester").execute(Task("Execute"))