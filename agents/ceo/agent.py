from agents.base_agent import BaseAgent
from agents.ceo.planner import CEOPlanner


class CEOAgent(BaseAgent):

    def __init__(self, runtime):

        super().__init__(runtime, "CEO")

        self.planner = CEOPlanner()

    @property
    def name(self):

        return "CEO"

    def run(self, task):

        print("CEO -> Research")

        research = self.delegate(
            "Research",
            task
        )

        print("CEO -> QA")

        qa = self.delegate(
            "QA",
            task
        )

        return {
            "research": research,
            "qa": qa
        }
