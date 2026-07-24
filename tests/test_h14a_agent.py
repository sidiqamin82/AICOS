import bootstrap

from agents.time.agent import TimeAgent


agent = TimeAgent()

result = agent.run(None)

print(result)

print("BaseAgent OK")
