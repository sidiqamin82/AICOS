from core.planner.planner import Planner
from core.planner.parser import TaskParser


class PlannerExecutor:

    def __init__(self, runtime):

        self.runtime = runtime

        self.parser = TaskParser()

        self.planner = Planner()

    def create_plan(self, prompt):

        instruction = f"""
Kamu adalah AI Planner.

Ubah permintaan user menjadi JSON array.

Setiap item memiliki:

- description
- tool (opsional)
- agent (opsional)
- args

Balas HANYA JSON.

User:

{prompt}
"""

        response = self.runtime.ai.ask(instruction)

        tasks = self.parser.parse(response.answer)

        self.planner.clear()

        for task in tasks:

            self.planner.add(task)

        return tasks

    def execute(self):

        results = []

        while self.planner.has_task():

            task = self.planner.next()

            task.start()

            try:

                if task.tool:

                    result = self.runtime.tool(

                        task.tool,

                        **task.args

                    )

                    task.complete(result.data)

                elif task.agent:

                    result = self.runtime.kernel.run(

                        task.agent,

                        task.description

                    )

                    task.complete(result)

                else:

                    task.complete(None)

            except Exception as e:

                task.fail(e)

            results.append(task)

        return results