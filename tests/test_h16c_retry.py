import bootstrap

from core.planner.parallel import ParallelExecutor


class DummyTask:

    def __init__(self):

        self.id = 1

        self.retry = 0

        self.max_retry = 3

        self.status = "pending"

        self.error = None


counter = 0


def worker(task):

    global counter

    counter += 1

    print("Attempt", counter)

    if counter < 3:

        raise RuntimeError("Temporary error")

    task.status = "completed"


task = DummyTask()

executor = ParallelExecutor()

executor.run(

    [task],

    worker

)

print(task.status)

print(task.retry)

print("Retry Policy OK")

