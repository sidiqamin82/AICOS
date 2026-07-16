import bootstrap

from core.runtime.runtime import Runtime


runtime = Runtime()

config = runtime.get("config")

print()

print("========== CONFIG ==========")

print(

    config.get(

        "project",

        "name"

    )

)

print(

    config.get(

        "project",

        "version"

    )

)

print(

    config.get(

        "ai",

        "provider"

    )

)

print(

    config.get(

        "ai",

        "model"

    )

)

print(

    config.get(

        "logging",

        "level"

    )

)