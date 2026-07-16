from dataclasses import dataclass, field


@dataclass
class ProductionPlan:

    campaign_score: int = 0

    priority: str = "NORMAL"

    required_agents: list = field(default_factory=list)

    editing_styles: list = field(default_factory=list)

    estimated_videos: int = 0

    hooks: int = 0

    storyboards: int = 0

    captions: int = 0

    thumbnails: int = 0

    risks: list = field(default_factory=list)