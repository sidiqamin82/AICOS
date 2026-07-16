import bootstrap

from parsers.campaign_parser import CampaignParser
from agents.ceo.planner import CEOPlanner


with open(
    "sandbox/campaign.txt",
    encoding="utf8"
) as f:

    raw = f.read()

campaign = CampaignParser().parse(raw)

planner = CEOPlanner()

plan = planner.build_plan(campaign)

print()

print("========== PRODUCTION PLAN ==========")

print()

print("Campaign Score :", plan.campaign_score)

print("Priority       :", plan.priority)

print()

print("Required Agent")

for agent in plan.required_agents:

    print("-", agent)

print()

print("Estimated Video :", plan.estimated_videos)

print("Hooks           :", plan.hooks)

print("Storyboards     :", plan.storyboards)

print("Captions        :", plan.captions)

print("Thumbnails      :", plan.thumbnails)

print()

print("Decision Reason")

for reason in plan.risks:

    print("-", reason)