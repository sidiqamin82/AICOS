import bootstrap

from core.runtime.runtime import Runtime
from core.planner.task import Task


runtime = Runtime()

task = Task(
    id=1,
    description="Cari AI terbaru",
    agent="CEO"
)

result = runtime.orchestrator.execute(
    task
)

print(result)
print("Delegation OK")

