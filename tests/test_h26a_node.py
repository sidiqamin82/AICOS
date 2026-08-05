from core.workflow import WorkflowNode


node = WorkflowNode(

    id="research",

    name="Research",

    agent="Research",

)

assert node.id == "research"

assert node.name == "Research"

assert node.agent == "Research"

assert node.status == "pending"

assert node.completed is False


node.complete(

    {

        "summary": "AI Agents"

    }

)

assert node.completed is True

assert node.status == "completed"

assert node.result["summary"] == "AI Agents"


node.reset()

assert node.completed is False

assert node.status == "pending"

print()

print("========== H26A Workflow Node ==========")

print("PASS")
