import bootstrap

from core.collaboration.workspace import SharedWorkspace
from core.collaboration.broadcast import BroadcastBus
from core.collaboration.request import RequestBus
from core.collaboration.consensus import Consensus
from core.collaboration.swarm import SwarmExecutor


workspace = SharedWorkspace()
broadcast = BroadcastBus()
request = RequestBus()
consensus = Consensus()
swarm = SwarmExecutor()

events = []


# ---------------------------------------------------
# Broadcast listeners
# ---------------------------------------------------

def qa_listener(payload):

    events.append(
        f"QA:{payload['message']}"
    )


def creative_listener(payload):

    events.append(
        f"Creative:{payload['message']}"
    )


broadcast.subscribe(
    "research_done",
    qa_listener,
)

broadcast.subscribe(
    "research_done",
    creative_listener,
)


# ---------------------------------------------------
# Request handlers
# ---------------------------------------------------

def research_agent(question):

    return f"Research Answer -> {question}"


def qa_agent(question):

    return f"QA Review -> {question}"


request.register(
    "Research",
    research_agent,
)

request.register(
    "QA",
    qa_agent,
)


# ---------------------------------------------------
# Swarm workers
# ---------------------------------------------------

def worker_research(task):

    workspace.write(
        "research",
        task,
    )

    return "research finished"


def worker_creative(task):

    workspace.write(
        "creative",
        task,
    )

    return "creative finished"


def worker_qa(task):

    workspace.write(
        "qa",
        task,
    )

    return "qa finished"


results = swarm.execute(

    [

        worker_research,

        worker_creative,

        worker_qa,

    ],

    "AI Agents"

)

assert len(results) == 3


# ---------------------------------------------------
# Workspace
# ---------------------------------------------------

assert workspace.read("research") == "AI Agents"

assert workspace.read("creative") == "AI Agents"

assert workspace.read("qa") == "AI Agents"


# ---------------------------------------------------
# Broadcast
# ---------------------------------------------------

broadcast.publish(

    "research_done",

    message="done"

)

assert len(events) == 2


# ---------------------------------------------------
# Request
# ---------------------------------------------------

answer = request.ask(

    "Research",

    "Latest AI"

)

assert answer.startswith("Research Answer")


review = request.ask(

    "QA",

    "Article"

)

assert review.startswith("QA Review")


# ---------------------------------------------------
# Consensus
# ---------------------------------------------------

winner = consensus.decide(

    [

        "YES",

        "YES",

        "NO",

    ]

)

assert winner == "YES"


print()

print("========== H24 Collaboration ==========")

print("Workspace  : PASS")

print("Broadcast  : PASS")

print("Request    : PASS")

print("Consensus  : PASS")

print("Swarm      : PASS")

print()

print("PASS")