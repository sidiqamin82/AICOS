import json


class JSONParser:

    def parse(

        self,

        text

    ):

        start = text.find("{")

        end = text.rfind("}")

        if start == -1 or end == -1:

            raise ValueError(

                "JSON not found."

            )

        return json.loads(

            text[start:end + 1]

        )