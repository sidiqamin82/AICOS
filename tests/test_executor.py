import bootstrap

from parsers.campaign_parser import CampaignParser
from agents.ceo.planner import CEOPlanner
from core.workflow.generator import WorkflowGenerator
from core.workflow.executor import WorkflowExecutor


with open(

    "sandbox/campaign.txt",

    encoding="utf8"

) as f:

    raw = f.read()

campaign = CampaignParser().parse(raw)

plan = CEOPlanner().build_plan(campaign)

workflow = WorkflowGenerator().generate(plan)

executor = WorkflowExecutor()

print()

print("===== EXECUTION =====")

print()

while True:

    executed = False

    for node in workflow.get_nodes():

        if node.agent in executor.completed:

            continue

        if executor.ready(node):

            print("RUN :", node.agent)

            executor.complete(node)

            executed = True

    if not executed:

        break

print()

print("DONE")

print()

print(executor.completed)