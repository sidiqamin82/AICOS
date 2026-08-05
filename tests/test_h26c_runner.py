from core.workflow.node import WorkflowNode
from core.workflow.builder import WorkflowBuilder
from core.workflow.runner import WorkflowRunner

print()
print("========== H26C Workflow Runner ==========")

builder = WorkflowBuilder()

builder.add(
    WorkflowNode("A")
)

builder.add(
    WorkflowNode("B")
)

builder.add(
    WorkflowNode("C")
)

builder.connect("A", "B")
builder.connect("B", "C")

runner = WorkflowRunner(builder)

result = runner.run()

assert result == ["A", "B", "C"]

print(result)

print("PASS")