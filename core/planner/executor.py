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

        print("[EXECUTOR] _execute_task started for task {0}: {1}".format(task.id, task.description[:60]))
        max_retry_iterations = 5

        for attempt in range(max_retry_iterations + 1):

            print("[EXECUTOR] task {0} retry attempt {1}/{2}".format(task.id, attempt, max_retry_iterations))
            task.start()

            try:

                if task.tool:

                    result = self.runtime.tool(

                        task.tool,

                        **task.args

                    )

                    output = result.data

                elif task.agent:

                    print("[EXECUTOR] task {0} calling orchestrator for agent={1}".format(task.id, task.agent))
                    output = self.runtime.orchestrator.execute(

                        task

                    )
                    print("[EXECUTOR] task {0} orchestrator returned, output={1}".format(task.id, str(output)[:80]))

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

            # Bug #4: Reflection recursion guard — only reflect once
            if task.reviewed:
                print("[EXECUTOR] task {0} already reviewed, skipping reflection".format(task.id))
                break
            task.reviewed = True

            # Wrap reflection in try/except so errors don't cascade to ParallelExecutor
            try:

                print("[EXECUTOR] task {0} calling reflection.review()".format(task.id))
                review = self.reflection.review(

                    original_prompt,

                    task.description,

                    output

                )
                print("[EXECUTOR] task {0} reflection returned: score={1:.2f} retry={2}".format(task.id, review.score, review.retry))

            except Exception as ref_err:

                print("[EXECUTOR] task {0} reflection ERROR: {1}. Forcing accept.".format(task.id, ref_err))
                break

            if review is not None:

                print(

                    "[Reflection] "

                    "score={0:.2f} "

                    "retry={1}".format(review.score, review.retry)

                )

                # Max retry guard
                if attempt >= max_retry_iterations:

                    print("[EXECUTOR] task {0} MAX RETRY ({1}) REACHED, forcing accept".format(task.id, max_retry_iterations))
                    task.review = review
                    break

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

            else:

                # Reflection failed — accept task as-is
                print("[Reflection] Accepting task (reflection error).")
                break

        finished.append(

            task

        )
        print("[EXECUTOR] _execute_task done for task {0}".format(task.id))

    def execute(

        self,

        tasks=None,

        original_prompt=""

    ):

        # Backward compatibility: if tasks is a string, treat it as a prompt
        if isinstance(tasks, str):
            original_prompt = tasks
            tasks = self.create_plan(original_prompt)

        if tasks is None:
            tasks = list(self.planner.pending())

        finished = []

        while len(finished) < len(tasks):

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
