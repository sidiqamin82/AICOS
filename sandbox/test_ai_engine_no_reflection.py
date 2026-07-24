import bootstrap

from core.runtime.runtime import Runtime

runtime = Runtime()

r = runtime.ai.ask("Balas hanya kata OK")

print(r.answer)

