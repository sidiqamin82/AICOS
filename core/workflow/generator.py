from core.workflow.workflow import Workflow
from core.workflow.node import WorkflowNode


class WorkflowGenerator:

    def generate(self, plan):

        workflow = Workflow()

        research = WorkflowNode("Research")

        creative = WorkflowNode("Creative")

        editing = WorkflowNode("Editing")

        qa = WorkflowNode("QA")

        caption = WorkflowNode("Caption")

        thumbnail = WorkflowNode("Thumbnail")

        publish = WorkflowNode("Publish")

        creative.depends_on("Research")

        editing.depends_on("Creative")

        qa.depends_on("Editing")

        caption.depends_on("Creative")

        thumbnail.depends_on("Creative")

        publish.depends_on("QA")

        workflow.add(research)

        workflow.add(creative)

        workflow.add(editing)

        workflow.add(qa)

        workflow.add(caption)

        workflow.add(thumbnail)

        workflow.add(publish)

        return workflow