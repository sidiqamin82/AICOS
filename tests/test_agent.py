import bootstrap

from core.runtime.runtime import Runtime

from agents.research.agent import ResearchAgent
from agents.creative.agent import CreativeAgent
from agents.ceo.agent import CEOAgent

from models.campaign import Campaign


runtime = Runtime()

research = ResearchAgent(runtime)

creative = CreativeAgent(runtime)

ceo = CEOAgent(runtime)

runtime.kernel.register(

    "Research",

    research

)

runtime.kernel.register(

    "Creative",

    creative

)

runtime.kernel.register(

    "CEO",

    ceo

)

campaign = Campaign(

    brand="Mykonos",

    product="15ml",

    campaign="Launch",

    platform=[

        "TikTok",

        "Instagram"

    ],

    objective="Reach 1 Million Views"

)

print()

print("========== AGENTS ==========")

print(research.name)

print(creative.name)

print(ceo.name)