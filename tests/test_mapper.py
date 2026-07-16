import bootstrap

from dataclasses import dataclass

from core.parser.mapper import ObjectMapper


@dataclass
class ResearchResult:

    trend: str

    hook: str

    confidence: int


mapper = ObjectMapper()

obj = mapper.map(

    {

        "trend": "Storytelling",

        "hook": "3 Detik Pertama",

        "confidence": 95

    },

    ResearchResult

)

print()

print("========== OBJECT ==========")

print(obj)