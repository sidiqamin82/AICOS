import bootstrap

from core.ai.factory import ProviderFactory


provider = ProviderFactory.create(

    "ollama"

)

print()

print("========== PROVIDER ==========")

print(

    type(provider).__name__

)

print()

print("========== HOST ==========")

print(provider.host)

print()

print("========== MODEL ==========")

print(provider.model)