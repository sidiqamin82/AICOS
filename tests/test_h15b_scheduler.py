import bootstrap

from core.planner.task import Task
from core.planner.scheduler import TaskScheduler


scheduler = TaskScheduler()

t0 = Task(0, "Start")
t1 = Task(1, "Research", depends=[0])
t2 = Task(2, "Creative", depends=[0])
t3 = Task(3, "QA", depends=[1, 2])

tasks = [t0, t1, t2, t3]

print(

    [t.id for t in scheduler.next(tasks)]

)

t0.complete({})

print(

    [t.id for t in scheduler.next(tasks)]

)

t1.complete({})
t2.complete({})

print(

    [t.id for t in scheduler.next(tasks)]

)

print("Scheduler OK")

