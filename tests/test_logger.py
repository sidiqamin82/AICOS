import bootstrap

from core.runtime.runtime import Runtime

runtime = Runtime()

logger = runtime.get(

    "logger"

)

logger.info(

    "Research",

    "Searching TikTok Trends"

)

logger.info(

    "Creative",

    "Generating 10 Hooks"

)

logger.warning(

    "QA",

    "Possible Copyright Risk"

)

logger.error(

    "Publish",

    "Upload Failed"
)