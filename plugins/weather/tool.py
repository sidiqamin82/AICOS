from core.plugin.sdk import Tool


class WeatherTool(Tool):

    name = "weather"
    description = "Get current weather information"
    parameters = {
        "type": "object",
        "properties": {
            "city": {
                "type": "string",
                "description": "City name"
            }
        },
        "required": ["city"]
    }

    def execute(self, **kwargs):
        city = kwargs.get("city", "unknown")
        return {"city": city, "temperature": 25, "condition": "sunny"}
