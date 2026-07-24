import bootstrap

from core.runtime.runtime import Runtime
from core.routing.ai_router import AIRouter


runtime = Runtime()

router = AIRouter(

    runtime.ai,

    [

        "Research",

        "Creative",

        "Thumbnail",

        "QA"

    ]

)

agent = router.route(

    "Buat artikel AI Agent"

)

print(agent)

assert isinstance(agent, str)

print("AI Router OK")

