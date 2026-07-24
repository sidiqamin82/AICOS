import bootstrap

from core.runtime.runtime import Runtime


runtime = Runtime()

runtime.memory.clear()

runtime.memory.add(

    "user",

    "Nama saya Sidiq."

)

runtime.memory.add(

    "assistant",

    "Baik, saya ingat nama Anda."

)

response = runtime.ask(

    "Siapa nama saya?"

)

print(

    response.answer

)

