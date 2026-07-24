import bootstrap

from core.routing.router import AgentRouter


router = AgentRouter()

router.register(

    "artikel",

    "Research"

)

router.register(

    "video",

    "Thumbnail"

)

router.register(

    "caption",

    "Caption"

)

assert router.route(

    "Buat artikel AI"

) == "Research"

assert router.route(

    "Buat video AI"

) == "Thumbnail"

assert router.route(

    "Caption Youtube"

) == "Caption"

assert router.route(

    "Tidak dikenal"

) is None

print("Router OK")

