import bootstrap

from core.memory.store import MemoryStore


store = MemoryStore(

    "memory_search_test.json"

)

store.clear()

store.add(

    "user",

    "Saya suka Python."

)

store.add(

    "assistant",

    "Python adalah bahasa pemrograman."

)

store.add(

    "user",

    "Saya tinggal di Bandung."

)

result = store.search(

    "Python"

)

assert len(result) == 2

print(result)

print("Memory Search OK")