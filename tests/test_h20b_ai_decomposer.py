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

from core.runtime.runtime import Runtime
from core.decomposition.ai_decomposer import AIGoalDecomposer


runtime = Runtime()

decomposer = AIGoalDecomposer(
    runtime.ai
)

tasks = decomposer.decompose(

    "Buat artikel AI lengkap dengan thumbnail dan caption."

)

for task in tasks:

    print(task)

assert len(tasks) >= 3

print("AI Goal Decomposer OK")

