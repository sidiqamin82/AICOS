import bootstrap

from core.runtime.runtime import Runtime

runtime = Runtime()

result = runtime.prompt.ask(

    "Research",

    campaign="Launch Monaco Royale",

    objective="Reach 1 Million Views"

)

print()

print("========== RESULT ==========")

print(result)