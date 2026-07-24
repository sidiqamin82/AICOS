import time

from concurrent.futures import ThreadPoolExecutor, as_completed

from core.events.bus import EventBus
from core.events.tracer import WorkflowTracer


class ParallelExecutor:

    def __init__(self, workers=4):
        self.pool = ThreadPoolExecutor(max_workers=workers)
        self.events = EventBus()
        self.tracer = WorkflowTracer()
        self.events.subscribe(
            "task_started",
            self.tracer
        )
        self.events.subscribe(
            "task_completed",
            self.tracer
        )
        self.events.subscribe(
            "task_retry",
            self.tracer
        )
        self.events.subscribe(
            "task_failed",
            self.tracer
        )

    def run(self, tasks, fn):

        futures = {}

        for task in tasks:

            future = self.pool.submit(
                fn,
                task
            )

            futures[future] = task

            self.events.emit(
                "task_started",
                task=task
            )

        while futures:

            for future in as_completed(futures):

                task = futures.pop(future)

                try:

                    future.result()

                    self.events.emit(
                        "task_completed",
                        task=task
                    )

                except Exception as e:

                    if task.retry < task.max_retry:

                        task.retry += 1

                        self.events.emit(
                            "task_retry",
                            task=task,
                            retry=task.retry
                        )

                        time.sleep(1)

                        future = self.pool.submit(
                            fn,
                            task
                        )

                        futures[future] = task

                        break

                    task.status = "failed"

                    task.error = str(e)

                    self.events.emit(
                        "task_failed",
                        task=task,
                        error=str(e)
                    )

                break

