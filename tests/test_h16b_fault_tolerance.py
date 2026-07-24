import bootstrap
import time

from core.planner.parallel import ParallelExecutor


class DummyTask:

    def __init__(self, id):

        self.id = id

        self.status = "pending"

        self.error = None


def worker(task):

    print("Start", task.id)

    time.sleep(1)

    if task.id == 2:

        raise RuntimeError("Boom!")

    task.status = "completed"

    print("Done", task.id)


tasks = [

    DummyTask(1),

    DummyTask(2),

    DummyTask(3),

]

executor = ParallelExecutor()

executor.run(

    tasks,

    worker

)

for task in tasks:

    print(

        task.id,

        task.status,

        task.error

    )

print("Fault Tolerance OK")

