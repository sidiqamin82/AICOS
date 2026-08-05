import bootstrap

from core.runtime.runtime import Runtime


runtime = Runtime()


# Filesystem
runtime.filesystem.write(
    "output/tool_test.txt",
    "hello",
)

assert runtime.filesystem.read(
    "output/tool_test.txt"
) == "hello"


# Terminal
terminal = runtime.terminal.run(
    "python --version"
)

assert terminal["returncode"] == 0


# HTTP
http = runtime.http.get(
    "https://httpbin.io/get"
)

assert http["status"] == 200


# Git
git = runtime.git.status()

assert git["returncode"] == 0


# Registry
tools = runtime.tools.all()

assert len(tools) >= 8

print()
print("========== H25 Tool Ecosystem ==========")
print("Filesystem : PASS")
print("Terminal   : PASS")
print("HTTP       : PASS")
print("Git        : PASS")
print("Registry   : PASS")
print()
print("PASS")