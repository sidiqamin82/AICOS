import bootstrap

from dataclasses import dataclass

from core.runtime.runtime import Runtime


@dataclass
class ResearchResult:

    trend: str
    hook: str
    confidence: int


runtime = Runtime()

runtime.ai.set_provider("mock")

runtime.ai.ask(

    "Cari trend TikTok parfum.",

    schema=ResearchResult

)