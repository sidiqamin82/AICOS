class DecisionRules:

    def evaluate(self, campaign):

        score = 0

        reasons = []

        # Platform

        if "TikTok" in campaign.platform:

            score += 30

            reasons.append("TikTok Campaign")

        if "Instagram" in campaign.platform:

            score += 15

            reasons.append("Instagram Campaign")

        # Brand

        if campaign.brand:

            score += 10

            reasons.append("Brand Identified")

        # Objective

        if campaign.objective:

            score += 20

            reasons.append("Goal Defined")

        # Reference

        if len(campaign.references) > 0:

            score += 10

            reasons.append("Has References")

        # Rules

        if len(campaign.rules) > 0:

            score += 15

            reasons.append("Campaign Rules")

        return score, reasons