import bootstrap

from core.runtime.runtime import Runtime
from core.planner.task import Task


runtime = Runtime()

task = Task(

    id=1,

    description="Jam sekarang",

    agent="time",

    tool="time"

)

result = runtime.orchestrator.execute(

    task

)

print(result)

print("Orchestrator OK")
