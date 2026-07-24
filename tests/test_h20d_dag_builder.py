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

from core.decomposition.decomposer import SubTask
from core.assignment.assigner import AgentAssigner
from core.workflow.dag_builder import DAGBuilder


tasks = [
    SubTask(1, "Research AI Agent"),
    SubTask(2, "Write article"),
    SubTask(3, "Review output"),
    SubTask(4, "Create thumbnail"),
    SubTask(5, "Create caption")
]

assigner = AgentAssigner()
builder = DAGBuilder()

tasks = assigner.assign(tasks)
tasks = builder.build(tasks)

for t in tasks:

    print(
        t.id,
        t.agent,
        t.depends
    )

assert tasks[0].depends == []
assert tasks[1].depends == [1]
assert tasks[3].depends == []

print("DAG Builder OK")

