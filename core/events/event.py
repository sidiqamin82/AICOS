from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Event:

    type: str

    payload: dict = field(default_factory=dict)

    source: str = "system"

    timestamp: datetime = field(

        default_factory=datetime.utcnow

    )
