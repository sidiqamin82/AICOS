import bootstrap

from core.memory.store import MemoryStore


store = MemoryStore(

    "memory_store_test.json"

)

store.clear()

store.add(

    "user",

    "Halo"

)

store.add(

    "assistant",

    "Hai"

)

assert len(

    store.history()

) == 2

assert len(

    store.persistent_history()

) == 2

print(

    store.persistent_history()

)

print(

    "MemoryStore OK"

)