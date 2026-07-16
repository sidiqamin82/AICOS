from core.ai.providers.mock import MockProvider
from core.ai.providers.ollama import OllamaProvider


class ProviderFactory:

    @staticmethod
    def create(

        name,

        config=None

    ):

        providers = {

            "mock": MockProvider,

            "ollama": OllamaProvider

        }

        provider = providers.get(

            name.lower()

        )

        if provider is None:

            raise ValueError(

                f"Unknown AI Provider : {name}"

            )

        return provider(

            config or {}

        )