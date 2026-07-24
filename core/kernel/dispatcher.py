class Dispatcher:

    def __init__(self, registry):

        self.registry = registry

    def dispatch(self, task):

        agent = self.registry.get(task.agent)

        if agent is None:

            print(f"[Dispatcher] Agent '{task.agent}' tidak ditemukan")

            return

        agent.run(task)
