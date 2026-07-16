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

result = runtime.ai.ask(
    "Cari trend TikTok",
    schema=ResearchResult
)

print()
print("========== STRUCTURED OUTPUT ==========")
print(result)