import bootstrap

from core.memory.manager import MemoryManager


memory = MemoryManager(

    conversation_limit=5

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

assert memory.size() == 3

assert memory.last()[0].content == "Jam berapa?"

for message in memory.history():

    print(

        message.role,

        message.content

    )

print("MemoryManager OK")