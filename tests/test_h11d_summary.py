import bootstrap

from core.memory.manager import MemoryManager


memory = MemoryManager()

memory.add(

    "user",

    "Halo"

)

memory.add(

    "assistant",

    "Hai"

)

memory.update_summary(

    "User menyapa. Assistant membalas."

)

print(

    memory.get_summary()

)

assert memory.get_summary() == "User menyapa. Assistant membalas."

print("SummaryMemory OK")