import bootstrap

from parsers.campaign_parser import CampaignParser
from agents.ceo.planner import CEOPlanner
from core.workflow.generator import WorkflowGenerator


with open(

    "sandbox/campaign.txt",

    encoding="utf8"

) as f:

    raw = f.read()


campaign = CampaignParser().parse(raw)

planner = CEOPlanner()

plan = planner.build_plan(campaign)

generator = WorkflowGenerator()

workflow = generator.generate(plan)

print()

print("=========== WORKFLOW ===========")

print()

for node in workflow.get_nodes():

    print(node.agent)

    if node.dependencies:

        print("  depends on :", node.dependencies)

    else:

        print("  depends on : NONE")

    print()