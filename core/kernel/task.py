from dataclasses import dataclass
from typing import Any


@dataclass
class Task:

    agent: str
    action: str
    payload: Any = None