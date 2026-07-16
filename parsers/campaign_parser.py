import re

from models.campaign import Campaign


class CampaignParser:

    def parse(self, text):

        campaign = Campaign()

        brand = re.search(r"Brand:\s*(.+)", text)

        if brand:
            campaign.brand = brand.group(1).strip()

        product = re.search(r"Produk:\s*(.+)", text)

        if product:
            campaign.product = product.group(1).strip()

        platform = re.search(r"Platform:\s*(.+)", text)

        if platform:

            campaign.platform = [

                x.strip()

                for x in platform.group(1).split(",")

            ]

        objective = re.search(r"Minimal Views:\s*(.+)", text)

        if objective:

            campaign.objective = objective.group(1)

        return campaign