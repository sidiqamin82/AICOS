import bootstrap

from core.runtime.runtime import Runtime


runtime = Runtime()

print()
print("========== BUILTIN TOOLS ==========")

for tool in runtime.tools.list():

    print("-", tool)

print()

print("========== TIME ==========")

print(

    runtime.tools.execute(

        "time"

    )

)

print()

print("========== FILESYSTEM ==========")

print(

    runtime.tools.execute(

        "filesystem",

        action="list",

        path="."

    )

)

print()

print("========== PYTHON ==========")

print(

    runtime.tools.execute(

        "python",

        script="sandbox/test_logger.py"

    )

)

print()

print("========== BROWSER ==========")

print(

    runtime.tools.execute(

        "browser"

    )

)