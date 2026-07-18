import bootstrap

from core.runtime.runtime import Runtime
from core.planner.executor import PlannerExecutor


runtime = Runtime()

executor = PlannerExecutor(

    runtime

)

tasks = executor.create_plan(

    "Jam berapa sekarang lalu buat ringkasan hasilnya."

)

for task in tasks:

    print(task.to_dict())