import bootstrap

from core.runtime.runtime import Runtime


runtime = Runtime()

storage = runtime.get("storage")

storage.save(

    "research_result",

    {

        "trend": "JJ",

        "hook": "Mini Perfume",

        "confidence": 95

    }

)

print()

print("========== FILES ==========")

print(storage.list())

print()

print("========== LOAD ==========")

print(

    storage.load(

        "research_result"

    )

)

print()

print("========== EXISTS ==========")

print(

    storage.exists(

        "research_result"

    )

)