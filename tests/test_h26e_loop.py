from core.workflow.builder import WorkflowBuilder
from core.workflow.runner import WorkflowRunner

print()

print("========== H26E Workflow Loop ==========")

builder = WorkflowBuilder()

builder.node("A")

builder.node("B").repeat(

    lambda ctx:

        ctx["loop"] < 2

)

builder.node("C")

builder.connect("A", "B")

builder.connect("B", "C")

runner = WorkflowRunner(builder)

result = runner.run(

    {

        "loop": 0

    }

)

assert result == [

    "A",

    "B",

    "B",

    "B",

    "C",

]

print(result)

print("PASS")
