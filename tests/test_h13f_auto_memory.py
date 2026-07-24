import bootstrap

from core.runtime.runtime import Runtime


runtime = Runtime()

runtime.memory.clear()

runtime.ask(

    "Halo"

)

runtime.ask(

    "Nama saya Sidiq"

)

runtime.ask(

    "Siapa nama saya?"

)

history = runtime.memory.persistent_history()

for item in history:

    print(item)

print()

print(

    "Total:",

    len(history)

)

print(

    "Automatic Memory OK"

)
