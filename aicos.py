"""
AICOS — AI Content Operating System

Public SDK:
    from aicos import Agent, Tool, subscribe, PluginLoader, Runtime
"""

import sys
import subprocess
from pathlib import Path


ROOT = Path(__file__).parent


# ── Public SDK ──
from core.plugin.sdk import Agent, Tool, subscribe
from core.plugin.loader import PluginLoader
from core.runtime.runtime import Runtime


# ── CLI Commands ──

def doctor():
    subprocess.run([sys.executable, str(ROOT / "tools" / "doctor.py")])


def test():
    subprocess.run([sys.executable, str(ROOT / "sandbox" / "test_agent.py")])


def build():
    print("Builder Ready")


def run(agent):
    print(f"Running Agent : {agent}")


def main():

    if len(sys.argv) < 2:
        print("""
AICOS CLI

Commands

doctor
build
test
run <agent>
""")
        return

    cmd = sys.argv[1]

    if cmd == "doctor":
        doctor()

    elif cmd == "build":
        build()

    elif cmd == "test":
        test()

    elif cmd == "run":

        if len(sys.argv) < 3:
            print("Agent required")
            return

        run(sys.argv[2])

    else:

        print("Unknown Command")


if __name__ == "__main__":
    main()
