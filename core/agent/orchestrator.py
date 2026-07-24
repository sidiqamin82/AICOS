class Orchestrator:

    def __init__(

        self,

        registry,

        broker=None

    ):

        self.registry = registry
        self.broker = broker

    def execute(
        self,
        task
    ):
        agent_name = task.agent or task.tool
        agent = self.registry.get(
            agent_name
        )
        if agent is None:
            raise ValueError(
                f"Unknown agent: {agent_name}"
            )
        return agent.run(
            task
        )

    def delegate(
        self,
        agent_name,
        task
    ):
        agent = self.registry.get(
            agent_name
        )
        if agent is None:
            raise ValueError(
                f"Unknown agent: {agent_name}"
            )
        return agent.run(
            task
        )
