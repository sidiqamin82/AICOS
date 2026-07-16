import bootstrap

from core.memory.manager import MemoryManager

memory = MemoryManager()

# Working Memory
memory.working.set(
    "trend",
    "JJ"
)

# Project Memory
memory.project.create("mykonos")

memory.project.set(
    "mykonos",
    "hook",
    "Mini Perfume"
)

# Knowledge Memory
memory.knowledge.add(
    "editing",
    "Fast Cut"
)

# Session Memory
memory.session.create("Research")

memory.session.set(
    "Research",
    "status",
    "Completed"
)

print()

print("===== WORKING =====")
print(memory.working.get("trend"))

print()

print("===== PROJECT =====")
print(memory.project.get("mykonos", "hook"))

print()

print("===== KNOWLEDGE =====")
print(memory.knowledge.get("editing"))

print()

print("===== SESSION =====")
print(memory.session.get("Research", "status"))