import time


class WorkflowTracer:

    def __init__(self):

        self.tasks = {}

    def __call__(self, event):

        task = event.payload.get("task")

        if task is None:
            return

        task_id = task.id

        if task_id not in self.tasks:

            self.tasks[task_id] = {
                "start": None,
                "end": None,
                "retry": 0,
                "status": None,
                "duration": 0
            }

        trace = self.tasks[task_id]

        if event.name == "task_started":

            trace["start"] = time.time()

            trace["status"] = "running"

        elif event.name == "task_retry":

            trace["retry"] += 1

        elif event.name == "task_completed":

            trace["end"] = time.time()

            trace["status"] = "completed"

            trace["duration"] = round(

                trace["end"] - trace["start"],

                3

            )

        elif event.name == "task_failed":

            trace["end"] = time.time()

            trace["status"] = "failed"

            trace["duration"] = round(

                trace["end"] - trace["start"],

                3

            )

    def report(self):

        return self.tasks

