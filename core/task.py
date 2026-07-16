from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Task:

    name: str

    payload: dict = field(default_factory=dict)

    priority: int = 1

    status: str = "WAITING"

    created_at: datetime = field(default_factory=datetime.now)

    result: dict | None = None