import bootstrap

from core.planner.parser import TaskParser

planner = TaskParser()

tasks = planner.parse(

"""
[
    {
        "description":"Cari waktu",

        "tool":"time"
    },
    {
        "description":"Hitung",

        "tool":"python",

        "args":{

            "expression":"2+2"

        }
    }
]
"""

)

assert len(tasks) == 2

assert tasks[0].tool == "time"

assert tasks[1].tool == "python"

assert tasks[1].args["expression"] == "2+2"

print("TaskParser OK")