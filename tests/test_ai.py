import bootstrap

from core.runtime.runtime import Runtime


runtime = Runtime()

result = runtime.ai.ask(

    "Hello AI"

)

print()

print("========== AI ==========")

print(result)