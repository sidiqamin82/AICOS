import bootstrap

from core.runtime.runtime import Runtime

runtime = Runtime()

print()

print("========== RUNTIME ==========")

print("Memory :", runtime.memory)

print("AI     :", runtime.ai)

print("Kernel :", runtime.kernel)

print("Prompt :", runtime.prompt)