from pathlib import Path

CHECKS = [
    "app",
    "core",
    "core/kernel",
    "core/memory",
    "core/events",
    "core/workflow",
    "core/router",
    "core/decision",
    "agents",
    "services",
    "memory",
    "workflows",
    "knowledge",
    "database",
    "assets",
    "config",
    "docs",
    "docs/adr",
    "logs",
    "output",
    "temp"
]


print("="*50)
print("AICOS PROJECT DOCTOR")
print("="*50)

ok = True

for item in CHECKS:

    if Path(item).exists():
        print(f"[OK] {item}")
    else:
        ok = False
        print(f"[MISS] {item}")

print()

if ok:
    print("PROJECT HEALTHY")
else:
    print("PROJECT BROKEN")