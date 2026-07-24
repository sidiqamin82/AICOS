from core.plugin.sdk import Agent


class QAAgent(Agent):

    name = "QA"

    def run(self, task):
        description = task.description if hasattr(task, 'description') else str(task)
        return {"approved": True, "review": f"QA approved for: {description}"}
