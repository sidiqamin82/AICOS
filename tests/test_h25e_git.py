import bootstrap

from core.tools import GitTool


tool = GitTool()

result = tool.status()

assert result["returncode"] == 0

assert (

    "On branch" in result["stdout"]

    or "HEAD detached" in result["stdout"]

)

print("PASS")