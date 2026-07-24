from core.planner.planner import Planner
from core.planner.parser import TaskParser
from core.planner.scheduler import TaskScheduler
from core.planner.parallel import ParallelExecutor

from core.reflection.reflection import ReflectionEngine
from core.reflection.retry import RetryPolicy


class PlannerExecutor:

    def __init__(

        self,

        runtime

    ):

        self.runtime = runtime

        self.parser = TaskParser()

        self.planner = Planner()

        self.scheduler = TaskScheduler()

        self.parallel = ParallelExecutor()

        self.reflection = ReflectionEngine(

            runtime.ai

        )

        self.retry = RetryPolicy()

        self.max_iteration = 10

    def create_plan(

        self,

        prompt

    ):

        instruction = f"""
Kamu adalah AI Planner.

Balas HANYA JSON.

Setiap item memiliki:

- description
- tool
- agent
- args

User:

{prompt}
"""

        response = self.runtime.ai.ask(

            instruction

        )

        tasks = self.parser.parse(

            response.answer

        )

        self.planner.clear()

        for task in tasks:

            self.planner.add(

                task

            )

        return tasks

    def _execute_task(
        self,
        task,
        original_prompt,
        finished
    ):
        attempt = 0

        while True:

            task.start()

            try:

                if task.tool:

                    result = self.runtime.tool(

                        task.tool,

                        **task.args

                    )

                    output = result.data

                elif task.agent:

                    output = self.runtime.orchestrator.execute(

                        task

                    )

                else:

                    output = None

                task.complete(

                    output

                )

            except Exception as e:

                output = str(e)

                task.fail(

                    e

                )

            review = self.reflection.review(

                original_prompt,

                task.description,

                output

            )

            print(

                f"[Reflection] "

                f"score={review.score:.2f} "

                f"retry={review.retry}"

            )

            if not self.retry.should_retry(

                review,

                attempt

            ):

                print(

                    "[Reflection] "

                    "Accepted."

                )

                task.review = review

                break

            attempt += 1

            if review.corrected_prompt:

                task.description = review.corrected_prompt

            if review.corrected_args:

                task.args.update(

                    review.corrected_args

                )

            print(

                "[Reflection] "

                "Correcting task..."

            )

        finished.append(
            task
        )

    def execute(

        self,

        tasks=None,

        original_prompt=""

    ):

        if tasks is None:
            tasks = list(self.planner.pending())

        finished = []

        while True:

            ready = self.scheduler.next(
                tasks
            )

            if not ready:

                unfinished = [
                    t.id
                    for t in tasks
                    if not t.finished
                ]

                if unfinished:
                    raise RuntimeError(
                        f"Deadlock detected: {unfinished}"
                    )

                break

            self.parallel.run(

                ready,

                lambda task: self._execute_task(
                    task,
                    original_prompt,
                    finished
                )

            )

        return finished
