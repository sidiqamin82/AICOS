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

        print(f"[PARALLEL] run() started with {len(tasks)} tasks: ids={[t.id for t in tasks]}")
        futures = {}

        for task in tasks:

            print(f"[PARALLEL] submitting future for task {task.id}")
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

                    print(f"[PARALLEL] waiting for task {task.id} future.result()...")
                    future.result()
                    print(f"[PARALLEL] task {task.id} future.result() completed OK")

                    self.events.emit(
                        "task_completed",
                        task=task
                    )

                except Exception as e:

                    print(f"[PARALLEL] task {task.id} failed with: {str(e)[:80]}")

                    if task.retry < task.max_retry:

                        task.retry += 1

                        self.events.emit(
                            "task_retry",
                            task=task,
                            retry=task.retry
                        )

                        time.sleep(1)

                        print(f"[PARALLEL] resubmitting task {task.id} (retry {task.retry}/{task.max_retry})")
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

        print(f"[PARALLEL] run() finished")

