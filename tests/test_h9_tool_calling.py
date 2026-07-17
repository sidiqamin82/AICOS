import bootstrap

from core.runtime.runtime import Runtime


runtime = Runtime()


response = runtime.ask(

    "Jam berapa sekarang?"

)


print("=" * 80)

print(type(response).__name__)

print(response.answer)

print("=" * 80)