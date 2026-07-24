import bootstrap

from core.planner.task import Task

t = Task(
    id=3,
    description="Publish",
    depends=[1,2]
)

assert not t.ready(
    {1}
)

assert t.ready(
    {1,2}
)

print(
    t.to_dict()
)

print(
    "Dependency OK"
)

