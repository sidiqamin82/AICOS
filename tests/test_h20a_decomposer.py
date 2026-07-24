import sys
import os

sys.path.insert(
    0,
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)

import bootstrap

from core.decomposition.decomposer import GoalDecomposer


planner = GoalDecomposer()

tasks = planner.decompose(

    "Buat artikel AI"

)

assert len(tasks) == 1

assert tasks[0].description == "Buat artikel AI"

print(tasks)

print("Goal Decomposer OK")

