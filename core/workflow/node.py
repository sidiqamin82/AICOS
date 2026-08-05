from dataclasses import dataclass, field


@dataclass
class WorkflowNode:
    """
    Represents a single node inside a workflow graph.
    """

    id: str
    name: str = ""
    agent: str | None = None
    depends: list[str] = field(default_factory=list)
    next: list[str] = field(default_factory=list)
    metadata: dict = field(default_factory=dict)
    status: str = "pending"
    result = None
    condition = None
    loop = None

    def complete(self, result=None):

        self.result = result

        self.status = "completed"

    def reset(self):

        self.result = None

        self.status = "pending"

    @property
    def completed(self):

        return self.status == "completed"

    def when(self, func):

        from core.workflow.condition import Condition

        self.condition = Condition(func)

        return self

    def repeat(self, func):

        from core.workflow.loop import Loop

        self.loop = Loop(func)

        return self

    # Backward-compatible alias used by WorkflowGenerator
    def depends_on(self, agent):

        self.depends.append(agent)

        return self
