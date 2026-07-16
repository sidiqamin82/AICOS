import bootstrap

from core.runtime.runtime import Runtime

from core.messages.builder import MessageBuilder


runtime = Runtime()

runtime.ai.set_provider(

    "mock"

)

messages = (

    MessageBuilder()

    .system(

        "Kamu adalah Research AI."

    )

    .user(

        "Cari tren TikTok parfum."

    )

    .build()

)

result = runtime.ai.chat(

    messages

)

print()

print("========== RESULT ==========")

print(result)