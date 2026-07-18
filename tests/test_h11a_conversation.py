import bootstrap

from core.memory.conversation import ConversationMemory


memory = ConversationMemory(

    max_messages=3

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

    "08:00"

)

assert memory.size() == 3

assert memory.last().pop().content == "08:00"

for message in memory.history():

    print(

        message.role,

        ":",

        message.content

    )

print("ConversationMemory OK")