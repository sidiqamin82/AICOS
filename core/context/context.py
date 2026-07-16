from dataclasses import dataclass, field


@dataclass
class Context:

    agent: str

    user: str | None = None

    project: str | None = None

    task: str | None = None

    working_memory: list = field(default_factory=list)

    session_memory: list = field(default_factory=list)

    project_memory: list = field(default_factory=list)

    knowledge_memory: list = field(default_factory=list)

    metadata: dict = field(default_factory=dict)