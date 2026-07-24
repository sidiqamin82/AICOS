import json
from pathlib import Path


class DiskMemory:

    def __init__(

        self,

        path="memory.json"

    ):

        self.path = Path(path)

        if not self.path.exists():

            self.path.write_text(

                "[]",

                encoding="utf-8"

            )

    def load(self):

        return json.loads(

            self.path.read_text(

                encoding="utf-8"

            )

        )

    def save(

        self,

        data

    ):

        self.path.write_text(

            json.dumps(

                data,

                indent=4,

                ensure_ascii=False

            ),

            encoding="utf-8"

        )

    def append(

        self,

        item

    ):

        data = self.load()

        data.append(item)

        self.save(data)

    def clear(self):

        self.save([])