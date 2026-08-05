import bootstrap

from core.tools import ToolRegistry


registry = ToolRegistry()


def hello(name):

    return f"Hello {name}"


registry.register(

    name="hello",

    description="Greeting tool",

    category="utility",

    handler=hello,

)


tool = registry.get("hello")

assert tool is not None

assert tool.name == "hello"

assert tool.category == "utility"

assert tool.handler("AICOS") == "Hello AICOS"

assert registry.categories() == ["utility"]

assert len(registry.all()) == 1

print("PASS")