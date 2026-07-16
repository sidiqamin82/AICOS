from agents.base_agent import BaseAgent
from agents.ceo.planner import CEOPlanner


class CEOAgent(BaseAgent):

    name = "CEO"

    def __init__(self, runtime):

        super().__init__(runtime, self.name)

        self.planner = CEOPlanner()

    def execute(self, campaign):

        print()

        print("===== CEO =====")

        plan = self.planner.build_plan(campaign)

        print()

        print("Campaign Score :", plan.campaign_score)

        print("Priority       :", plan.priority)

        print()

        print("Required Agents")

        for agent in plan.required_agents:

            print("-", agent)

        print()

        self.finish()