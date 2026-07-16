import bootstrap

from core.messages.builder import MessageBuilder


messages = (

    MessageBuilder()

    .system(

        "Kamu adalah AI Research."

    )

    .user(

        "Cari trend parfum."

    )

    .assistant(

        "Baik."

    )

    .build()

)

print()

print("========== MESSAGES ==========")

print()

for message in messages:

    print(

        message.role,

        ":",

        message.content

    )