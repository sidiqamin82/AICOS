import bootstrap

from core.tools import TerminalTool


tool = TerminalTool()


result = tool.run(

    "python --version"

)

assert result["returncode"] == 0

assert "Python" in result["stdout"] or "Python" in result["stderr"]

print("PASS")