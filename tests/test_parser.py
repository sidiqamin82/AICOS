import bootstrap

from parsers.campaign_parser import CampaignParser


with open(

    "sandbox/campaign.txt",

    encoding="utf8"

) as f:

    text = f.read()

parser = CampaignParser()

campaign = parser.parse(text)

print()

print("====== CAMPAIGN ======")

print()

print(campaign)