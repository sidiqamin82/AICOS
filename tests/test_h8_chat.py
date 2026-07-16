import bootstrap

from core.runtime.runtime import Runtime


runtime = Runtime()

response = runtime.ai.ask(

    "Balas dengan kata: CHAT_OK"

)

print(type(response).__name__)

print(response.answer)

print(response.confidence)