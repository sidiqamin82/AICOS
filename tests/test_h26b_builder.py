from core.workflow.node import WorkflowNode
from core.workflow.builder import WorkflowBuilder

print()
print("========== H26B Workflow Builder ==========")

builder = WorkflowBuilder()

builder.add(
    WorkflowNode("A")
)

builder.add(
    WorkflowNode("B")
)

builder.connect("A", "B")

assert builder.get("A").next == ["B"]

assert len(builder.all()) == 2

assert builder.start().id == "A"

print("PASS")
