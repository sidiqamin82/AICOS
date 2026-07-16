from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent


class Builder:

    def __init__(self):
        self.root = ROOT

    def create(self, path):
        p = self.root / path

        if path.endswith(".py") or path.endswith(".yaml") or path.endswith(".md"):
            p.parent.mkdir(parents=True, exist_ok=True)
            p.touch(exist_ok=True)
            print(f"[FILE] {path}")

        else:
            p.mkdir(parents=True, exist_ok=True)
            print(f"[DIR ] {path}")

    def sprint2(self):

        folders = [
            "core",
            "core/ai",
            "core/memory",
            "core/workflow",
            "core/router",
            "core/events",
            "agents",
            "memory",
            "workflows",
        ]

        for folder in folders:
            self.create(folder)

        files = [
            "core/__init__.py",
            "core/base_agent.py",
            "core/task.py",
            "core/workflow.py",
            "core/router.py",
            "core/memory.py",
            "core/event.py",
            "core/registry.py",
            "agents/__init__.py",
        ]

        for file in files:
            self.create(file)

        print()
        print("Sprint2 Structure Created")


def main():

    builder = Builder()

    if len(sys.argv) < 2:
        print("Usage : python tools/builder.py sprint2")
        return

    cmd = sys.argv[1].lower()

    if cmd == "sprint2":
        builder.sprint2()

    else:
        print("Unknown Command")


if __name__ == "__main__":
    main()