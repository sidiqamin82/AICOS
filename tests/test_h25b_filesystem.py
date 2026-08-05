import bootstrap

from pathlib import Path

from core.tools import FilesystemTool


tool = FilesystemTool()

tmp = Path("output")

tmp.mkdir(exist_ok=True)

file = tmp / "hello.txt"


tool.write(

    file,

    "Hello",

)

assert tool.exists(file)

assert tool.read(file) == "Hello"


tool.append(

    file,

    " World",

)

assert tool.read(file) == "Hello World"


files = tool.list(tmp)

assert "hello.txt" in files


tool.delete(file)

assert not tool.exists(file)

print("PASS")