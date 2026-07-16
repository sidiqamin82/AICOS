import bootstrap

from core.runtime.runtime import Runtime


runtime = Runtime()

provider = runtime.ai.provider

print()

print("========== AI CONFIG ==========")

print("Host        :", provider.host)

print("Model       :", provider.model)

print("Temperature :", provider.temperature)

print("Timeout     :", provider.timeout)