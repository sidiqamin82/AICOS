from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class AgentMessage:

    sender: str

    receiver: str

    content: dict

    timestamp: str = field(

        default_factory=lambda:

        datetime.now().isoformat()

    )
