import bootstrap

from core.ai.providers.ollama import OllamaProvider


provider = OllamaProvider()

print()

print("========== ASK ==========")

result = provider.ask(

    "Perkenalkan dirimu dalam satu kalimat."

)

print()

print(result)
