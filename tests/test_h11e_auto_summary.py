import bootstrap

from core.memory.manager import MemoryManager


memory = MemoryManager(

    conversation_limit=10,

    summary_trigger=4

)

memory.add(

    "user",

    "Halo"

)

memory.add(

    "assistant",

    "Hai"

)

memory.add(

    "user",

    "Jam berapa?"

)

memory.add(

    "assistant",

    "Sekarang pukul 08:00"

)

print(memory.get_summary())

assert "Jam berapa?" in memory.get_summary()

assert "08:00" in memory.get_summary()

print("AutoSummary OK")