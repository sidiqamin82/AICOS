from core.workflow.builder import WorkflowBuilder
from core.workflow.runner import WorkflowRunner

builder = WorkflowBuilder()

builder.node("A")

builder.node("B").when(
    lambda ctx: ctx["run"]
)

builder.node("C")

workflow = builder.build()

runner = WorkflowRunner(workflow)

print("\n========== H26D Workflow Condition ==========")

assert runner.run({"run": True}) == ["A", "B", "C"]

assert runner.run({"run": False}) == ["A", "C"]

print("PASS")
