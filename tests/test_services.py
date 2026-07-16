import bootstrap

from core.runtime.runtime import Runtime

runtime = Runtime()

print()

print("========== SERVICES ==========")

for service in runtime.services.list():

    print("-", service)

print()

print("========== LOOKUP ==========")

print(runtime.get("memory"))

print(runtime.get("ai"))

print(runtime.get("kernel"))

print(runtime.get("prompt"))