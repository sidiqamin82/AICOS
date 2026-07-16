import json
from pathlib import Path


class Storage:

    def __init__(self):

        self.root = Path("output")

        self.root.mkdir(
            parents=True,
            exist_ok=True
        )

    def save(
        self,
        name,
        data
    ):

        file = self.root / f"{name}.json"

        with open(
            file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                indent=4,
                ensure_ascii=False,
                default=str
            )

        return file

    def load(
        self,
        name
    ):

        file = self.root / f"{name}.json"

        if not file.exists():

            return None

        with open(
            file,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)

    def exists(
        self,
        name
    ):

        file = self.root / f"{name}.json"

        return file.exists()

    def delete(
        self,
        name
    ):

        file = self.root / f"{name}.json"

        if file.exists():

            file.unlink()

            return True

        return False

    def list(self):

        return sorted(

            file.stem

            for file in self.root.glob("*.json")

        )