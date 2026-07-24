import bootstrap

from core.runtime.runtime import Runtime
from core.planner.executor import PlannerExecutor


runtime = Runtime()

planner = PlannerExecutor(

    runtime

)

planner.create_plan(

    "Jam berapa sekarang?"

)

tasks = planner.execute(

    "Jam berapa sekarang?"

)

for task in tasks:

    print(

        task.to_dict()

    )

print("Planner Reflection OK")