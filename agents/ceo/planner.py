from models.production_plan import ProductionPlan
from core.decision.rules import DecisionRules


class CEOPlanner:

    def __init__(self):

        self.rules = DecisionRules()

    def build_plan(self, campaign):

        score, reasons = self.rules.evaluate(campaign)

        plan = ProductionPlan()

        plan.campaign_score = score

        if score >= 70:

            plan.priority = "HIGH"

        elif score >= 40:

            plan.priority = "MEDIUM"

        else:

            plan.priority = "LOW"

        plan.required_agents = [

            "Research",

            "Creative",

            "Editing",

            "QA",

            "Caption",

            "Thumbnail",

            "Publish"

        ]

        plan.editing_styles = [

            "JJ",

            "Storytelling",

            "Comparison",

            "Meme"

        ]

        if score >= 70:

            plan.estimated_videos = 120

            plan.hooks = 300

            plan.storyboards = 80

            plan.captions = 120

            plan.thumbnails = 40

        elif score >= 40:

            plan.estimated_videos = 60

            plan.hooks = 120

            plan.storyboards = 30

            plan.captions = 60

            plan.thumbnails = 20

        else:

            plan.estimated_videos = 20

            plan.hooks = 30

            plan.storyboards = 10

            plan.captions = 20

            plan.thumbnails = 10

        plan.risks = reasons

        return plan