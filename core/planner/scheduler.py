class TaskScheduler:

    def next(self, tasks):

        completed = {

            task.id

            for task in tasks

            if task.finished

        }

        print(f"[SCHEDULER] next() called, task statuses: {[(t.id, t.status) for t in tasks]}")
        print(f"[SCHEDULER] completed ids: {completed}")

        ready = []

        for task in tasks:

            if task.finished:
                continue

            if task.ready(completed):

                ready.append(task)

        print(f"[SCHEDULER] ready tasks: {[t.id for t in ready]}")
        return ready

