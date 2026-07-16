import bootstrap

from core.runtime.runtime import Runtime


runtime = Runtime()

response = runtime.ai.ask("Halo")

print(type(response).__name__)

print(response.answer)

print(response.confidence)

print(response.has_tool_call())

print(response.tool_call)