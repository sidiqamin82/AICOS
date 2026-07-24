import time
import bootstrap

from core.events.bus import EventBus
from core.events.tracer import WorkflowTracer


class Task:

    def __init__(self):

        self.id = 1


task = Task()

bus = EventBus()

tracer = WorkflowTracer()

for event in (

    "task_started",

    "task_retry",

    "task_completed",

    "task_failed"

):

    bus.subscribe(

        event,

        tracer

    )

bus.emit(

    "task_started",

    task=task

)

time.sleep(

    1

)

bus.emit(

    "task_retry",

    task=task

)

bus.emit(

    "task_completed",

    task=task

)

print(

    tracer.report()

)

print(

    "Tracer OK"

)

