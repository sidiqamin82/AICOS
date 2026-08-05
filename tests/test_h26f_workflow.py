from core.workflow import WorkflowAutomation

print()

print("========== H26F Workflow Automation ==========")

workflow = WorkflowAutomation()

workflow.node("Research")

workflow.node("Creative")

workflow.node("QA")

workflow.node("Publish")

workflow.connect(

    "Research",

    "Creative",

)

workflow.connect(

    "Creative",

    "QA",

)

workflow.connect(

    "QA",

    "Publish",

)

result = workflow.run()

assert result == [

    "Research",

    "Creative",

    "QA",

    "Publish",

]

print(result)

print("PASS")
