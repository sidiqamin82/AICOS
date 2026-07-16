import bootstrap

from core.runtime.runtime import Runtime


runtime = Runtime()

runtime.tools.load_builtin()

print()

print("========== TOOLS ==========")

for tool in runtime.tools.list():

    print("-", tool)

print()

print(

    runtime.tools.execute(

        "echo",

        "Halo AICOS"

    )

)