import bootstrap

from core.collaboration.swarm import SwarmExecutor


swarm = SwarmExecutor()


def research(task):

    return f"Research:{task}"


def creative(task):

    return f"Creative:{task}"


def qa(task):

    return f"QA:{task}"


results = swarm.execute(

    [

        research,

        creative,

        qa,

    ],

    "AI"

)

assert len(results) == 3

assert "Research:AI" in results

assert "Creative:AI" in results

assert "QA:AI" in results

print("PASS")