from core.ai.factory import ProviderFactory
from core.ai.dispatcher import AIDispatcher

from core.messages.builder import MessageBuilder
from core.messages.message import Message

from core.parser.json_parser import JSONParser
from core.parser.mapper import ObjectMapper
from core.parser.schema import SchemaBuilder


class AIEngine:
    MAX_TOOL_ROUND = 8

    def __init__(
        self,
        config,
        tools=None,
        memory=None
    ):
        self.config = config
        self.tools = tools
        self.memory = memory

        provider_name = config["ai"]["provider"]
        self.provider = ProviderFactory.create(provider_name, config)

        self.dispatcher = AIDispatcher()

        self.parser = JSONParser()
        self.mapper = ObjectMapper()
        self.schema = SchemaBuilder()

    def _tool_schema(self):
        if self.tools is None:
            return []

        payload = []
        for name in self.tools.list():
            tool = self.tools.get(name)
            payload.append(
                {
                    "type": "function",
                    "function": {
                        "name": tool.name,
                        "description": getattr(tool, "description", ""),
                        "parameters": getattr(
                            tool,
                            "parameters",
                            {
                                "type": "object",
                                "properties": {},
                                "required": [],
                            },
                        ),
                    },
                }
            )

        return payload

    def _execute_tool(self, call):
        if self.tools is None:
            raise RuntimeError("ToolManager is not attached.")

        return self.tools.execute(call.name, **call.arguments)

    def chat(self, messages, schema=None):
        if schema is not None:
            builder = MessageBuilder()
            builder.extend(messages)
            builder.system("Balas HANYA JSON.\n\n" + self.schema.build(schema))
            messages = builder.build()

        for _ in range(self.MAX_TOOL_ROUND):
            result = self.provider.chat(messages, tools=self._tool_schema())
            response = self.dispatcher.dispatch(result)

            if not response.has_tool_call():
                if schema is None:
                    return response

                parsed = self.parser.parse(response.answer)
                return self.mapper.map(parsed, schema)

            tool_result = self._execute_tool(response.tool_call)

            messages.append(
                Message(role="assistant", content=response.answer)
            )
            messages.append(
                Message(role="tool", content=str(tool_result.data))
            )

        raise RuntimeError(
            "Maximum tool-call iterations exceeded."
        )

    def _inject_memory(

        self,

        builder,

        prompt

    ):

        if not hasattr(

            self,

            "memory"

        ):

            return

        memories = self.memory.search(

            prompt

        )

        if not memories:

            return

        context = []

        for item in memories:

            context.append(

                f'{item["role"]}: {item["content"]}'

            )

        builder.system(

            "Relevant Memory:\n\n"

            +

            "\n".join(

                context

            )

        )

    def ask(self, prompt, schema=None):
        builder = MessageBuilder()

        self._inject_memory(

            builder,

            prompt

        )

        if self.memory is not None:

            self.memory.add(

                "user",

                prompt

            )

        builder.user(
            prompt
        )

        messages = builder.build()

        response = self.chat(
            messages,
            schema
        )

        if (

            self.memory is not None

            and

            schema is None

        ):

            self.memory.add(

                "assistant",

                response.answer

            )

        return response

    def set_provider(self, provider, config=None):
        self.provider = ProviderFactory.create(provider, config or self.config)
