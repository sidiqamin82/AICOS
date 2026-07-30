import bootstrap

from core.collaboration.consensus import Consensus


c = Consensus()

votes = [

    "YES",

    "YES",

    "NO",

    "YES",

]

winner = c.decide(votes)

assert winner == "YES"

score = c.score(votes)

assert score["YES"] == 0.75

assert score["NO"] == 0.25

print("PASS")