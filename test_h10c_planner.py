import bootstrap

from core.planner.task import Task
from core.planner.planner import Planner


planner = Planner()

planner.add(
    Task(
        id=1,
        description="Cari waktu",
        tool="time"
    )
)

planner.add(
    Task(
        id=2,
        description="Hitung 2+2",
        tool="python"
    )
)

assert planner.has_task()

task = planner.next()

assert task.id == 1

task = planner.next()

assert task.id == 2

assert planner.has_task() is False

print("Planner OK")