import bootstrap

from core.runtime.runtime import Runtime
from core.planner.executor import PlannerExecutor


runtime = Runtime()

executor = PlannerExecutor(

    runtime

)

executor.create_plan(

    "Jam berapa sekarang?"

)

tasks = executor.execute(

    "Jam berapa sekarang?"

)

for task in tasks:

    print(

        task.to_dict()

    )

print("Autonomous Loop OK")

