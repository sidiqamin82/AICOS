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

from core.decomposition.decomposer import GoalDecomposer, SubTask
from core.assignment.assigner import AgentAssigner


decomposer = GoalDecomposer()

assigner = AgentAssigner()

goal = "Buat artikel AI lengkap dengan thumbnail dan caption."

tasks = decomposer.decompose(goal)

tasks = assigner.assign(tasks)

for t in tasks:

    print(t.id, t.agent)

assert tasks[0].agent is not None

print("Agent Assigner OK")

