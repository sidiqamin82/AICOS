import bootstrap

from core.loader import AgentLoader
from core.kernel.kernel import Kernel

kernel = Kernel()

loader = AgentLoader()

loader.load(kernel)

print()

print("========== REGISTERED AGENTS ==========")

print()

for name in kernel.registry.list():

    print(name)