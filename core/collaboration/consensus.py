from collections import Counter


class Consensus:

    """
    Majority voting.
    """

    def decide(self, votes):

        if not votes:

            raise ValueError(
                "No votes provided."
            )

        counter = Counter(votes)

        winner = counter.most_common(1)[0][0]

        return winner

    def score(self, votes):

        counter = Counter(votes)

        total = sum(counter.values())

        result = {}

        for key, value in counter.items():

            result[key] = value / total

        return result