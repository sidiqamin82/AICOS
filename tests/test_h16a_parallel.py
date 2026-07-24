import bootstrap
import time

from core.planner.parallel import ParallelExecutor


class DummyTask:

    def __init__(self, id):
        self.id = id


def worker(task):

    print("Start", task.id)

    time.sleep(2)

    print("Done", task.id)


executor = ParallelExecutor()

start = time.time()

executor.run(

    [

        DummyTask(1),

        DummyTask(2),

        DummyTask(3)

    ],

    worker

)

elapsed = time.time() - start

print(

    "Elapsed:",

    elapsed

)

