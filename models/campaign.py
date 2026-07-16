from dataclasses import dataclass, field


@dataclass
class Campaign:

    brand: str = ""

    product: str = ""

    campaign: str = ""

    platform: list = field(default_factory=list)

    brief: str = ""

    hashtags: list = field(default_factory=list)

    rules: list = field(default_factory=list)

    references: list = field(default_factory=list)

    assets: list = field(default_factory=list)

    objective: str = ""

    deadline: str = ""