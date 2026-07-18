import bootstrap

from core.runtime.runtime import Runtime
from core.planner.executor import PlannerExecutor


runtime = Runtime()

planner = PlannerExecutor(runtime)

planner.create_plan(

    "Cari waktu sekarang"

)

results = planner.execute()

for task in results:

    print(task.to_dict())