import bootstrap

from core.runtime.runtime import Runtime


runtime = Runtime()

print(runtime.agents.list())

assert "time" in runtime.agents.list()

agent = runtime.agents.get("time")

result = agent.run(None)

print(result)

print("AgentRegistry OK")
