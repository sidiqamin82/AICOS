import json

from core.planner.task import Task


class TaskParser:

    def parse(self, text):

        if not text:

            return []

        data = json.loads(text)

        tasks = []

        for i, item in enumerate(data, start=1):

            tasks.append(

                Task(

                    id=i,

                    description=item.get(

                        "description",

                        ""

                    ),

                    agent=item.get(

                        "agent"

                    ),

                    tool=item.get(

                        "tool"

                    ),

                    args=item.get(

                        "args",

                        {}

                    )

                )

            )

        return tasks