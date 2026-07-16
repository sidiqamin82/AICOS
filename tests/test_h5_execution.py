import bootstrap

from core.runtime.runtime import Runtime

runtime = Runtime()

print(runtime.tools.list())

print(runtime.tools.execute("time"))

print(

    runtime.tools.execute(

        "python",

        code="print('Hello Tool Executor')"

    )

)

print(

    runtime.tools.execute(

        "filesystem",

        action="list"

    )

)