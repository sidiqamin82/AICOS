from core.ai.factory import ProviderFactory
from core.ai.dispatcher import AIDispatcher

from core.parser.json_parser import JSONParser
from core.parser.mapper import ObjectMapper
from core.parser.schema import SchemaBuilder

from core.messages.builder import MessageBuilder


class AIEngine:

    def __init__(self, config):

        self.config = config

        self.provider = ProviderFactory.create(
            config.get(
                "provider",
                "mock"
            ),
            config
        )

        self.dispatcher = AIDispatcher()

        self.parser = JSONParser()
        self.mapper = ObjectMapper()
        self.schema = SchemaBuilder()

    def chat(
        self,
        messages,
        schema=None
    ):

        if schema is not None:

            builder = MessageBuilder()

            builder.extend(messages)

            builder.system(

                "Balas HANYA dalam format JSON berikut:\n\n"

                + self.schema.build(schema)

            )

            messages = builder.build()

        result = self.provider.chat(
            messages
        )

        if schema is None:

            return self.dispatcher.dispatch(
                result
            )

        data = self.parser.parse(
            result["answer"]
        )

        return self.mapper.map(
            data,
            schema
        )

    def ask(
        self,
        prompt,
        schema=None
    ):

        return self.chat(

            MessageBuilder()

            .user(prompt)

            .build(),

            schema

        )

    def set_provider(
        self,
        provider,
        config=None
    ):

        self.provider = ProviderFactory.create(
            provider,
            config or self.config
        )