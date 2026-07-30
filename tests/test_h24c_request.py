import bootstrap

from core.collaboration.request import RequestBus


bus = RequestBus()


def research(msg):

    return f"Research:{msg}"


def qa(msg):

    return f"QA:{msg}"


bus.register(
    "Research",
    research,
)

bus.register(
    "QA",
    qa,
)

assert (
    bus.ask(
        "Research",
        "AI"
    )
    == "Research:AI"
)

assert (
    bus.ask(
        "QA",
        "Hello"
    )
    == "QA:Hello"
)

print("PASS")