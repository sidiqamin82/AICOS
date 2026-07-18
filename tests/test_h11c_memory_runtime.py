import bootstrap

from core.runtime.runtime import Runtime


runtime = Runtime()

runtime.ask("Halo")
runtime.ask("Nama saya Sidiq.")

response = runtime.ask(
    "Siapa nama saya?"
)

print(response.answer)

print(
    runtime.memory.size()
)

