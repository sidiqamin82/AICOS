class TaskScheduler:

    def next(self, tasks):

        completed = {

            task.id

            for task in tasks

            if task.finished

        }

        ready = []

        for task in tasks:

            if task.finished:
                continue

            if task.ready(completed):

                ready.append(task)

        return ready

