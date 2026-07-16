import bootstrap

from core.runtime.runtime import Runtime
from core.messages.builder import MessageBuilder

runtime = Runtime()

messages = (

    MessageBuilder()

    .system("Kamu adalah AI yang menjawab singkat.")

    .user("Perkenalkan dirimu dalam satu kalimat.")

    .build()

)

print(

    runtime.ai.chat(

        messages

    )

)