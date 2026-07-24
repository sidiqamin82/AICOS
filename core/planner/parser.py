import json
import re

from core.planner.task import Task


class TaskParser:

    def parse(self, text):

        text = text.strip()

        # cari object atau array JSON pertama
        match = re.search(
            r"\{.*\}|\[.*\]",
            text,
            re.DOTALL
        )

        if not match:
            raise ValueError(
                f"No JSON found in: {text[:200]}"
            )

        data = json.loads(match.group())

        while isinstance(data, str):
            data = json.loads(data)

        if isinstance(data, dict):
            data = [data]

        if not isinstance(data, list):
            raise ValueError(
                f"Planner output invalid: {type(data)}"
            )

        tasks = []

        for index, item in enumerate(data, start=1):

            # kalau item ternyata masih string,
            # parse lagi menjadi object
            if isinstance(item, str):
                item = json.loads(item)

            if not isinstance(item, dict):
                raise ValueError(
                    f"Task item invalid: {type(item)}"
                )

            tasks.append(
                Task(
                    id=index,
                    description=item.get(
                        "description",
                        ""
                    ),
                    tool=item.get(
                        "tool"
                    ),
                    agent=item.get(
                        "agent"
                    ),
                    args=item.get(
                        "args",
                        {}
                    )
                )
            )

        return tasks