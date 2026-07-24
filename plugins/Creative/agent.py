from core.plugin.sdk import Agent


class CreativeAgent(Agent):

    name = "Creative"

    def run(self, task):
        description = task.description if hasattr(task, 'description') else str(task)
        return {"draft": f"Creative draft for: {description}"}
