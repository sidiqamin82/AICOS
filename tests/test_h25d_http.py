import bootstrap

from core.tools import HTTPTool


tool = HTTPTool()


response = tool.get(

    "https://httpbin.io/get"

)

assert response["status"] == 200

assert response["json"] is not None

assert "url" in response["json"]

print("PASS")