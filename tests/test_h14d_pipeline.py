import bootstrap

from core.runtime.runtime import Runtime


runtime = Runtime()

planner = runtime.planner

tasks = planner.create_plan(
    "Jam berapa sekarang?"
)

planner.execute(tasks)

for task in tasks:
    print(task.to_dict())

print("Planner -> Orchestrator OK")
