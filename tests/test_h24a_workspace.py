import bootstrap

from core.collaboration.workspace import SharedWorkspace


ws = SharedWorkspace()

ws.write(
    "research",
    {
        "facts": [
            "AI",
            "Agents"
        ]
    }
)

assert ws.exists("research")

data = ws.read("research")

assert data["facts"][0] == "AI"

data["facts"].append("BAD")

assert len(
    ws.read("research")["facts"]
) == 2

ws.delete("research")

assert not ws.exists("research")

print("PASS")

