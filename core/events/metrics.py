import time


class MetricsCollector:

    def __init__(self):

        self.started = 0
        self.completed = 0
        self.failed = 0
        self.retried = 0

        self.start_time = None
        self.end_time = None

    def __call__(self, event):

        if event.name == "task_started":

            self.started += 1

            if self.start_time is None:
                self.start_time = time.time()

        elif event.name == "task_completed":

            self.completed += 1

            self.end_time = time.time()

        elif event.name == "task_failed":

            self.failed += 1

            self.end_time = time.time()

        elif event.name == "task_retry":

            self.retried += 1

    def summary(self):

        duration = 0

        if self.start_time and self.end_time:

            duration = self.end_time - self.start_time

        return {

            "started": self.started,

            "completed": self.completed,

            "failed": self.failed,

            "retried": self.retried,

            "duration": round(duration, 3)

        }

