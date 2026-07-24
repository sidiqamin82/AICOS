import bootstrap

from core.memory.store import MemoryStore


store = MemoryStore(

    "memory_rank.json"

)

store.clear()

store.add(

    "user",

    "Saya suka Python"

)

store.add(

    "assistant",

    "Python adalah bahasa pemrograman"

)

store.add(

    "assistant",

    "Saya suka kopi"

)

store.add(

    "assistant",

    "Python memiliki GIL"

)

result = store.search(

    "Python bahasa"

)

for r in result:

    print(

        r

    )

print(

    "Ranking OK"

)
