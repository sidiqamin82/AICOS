import bootstrap

from core.runtime.runtime import Runtime


runtime = Runtime()

print()

print("========== PROVIDER ==========")

print(

    type(

        runtime.ai.provider

    ).__name__

)

print()

print("========== RESULT ==========")

print(

    runtime.ai.ask(

        "Hello"

    )

)