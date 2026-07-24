from core.plugin.sdk import Agent


class ResearchAgent(Agent):

    name = "Research"

    def run(self, task):
        description = task.description if hasattr(task, 'description') else str(task)
        return {"research": f"Research completed for: {description}"}
