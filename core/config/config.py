import json
from pathlib import Path


class Config:

    def __init__(self):

        self.file = Path("config/app.json")

        self.data = {}

        self.load()

    def load(self):

        with open(

            self.file,

            "r",

            encoding="utf-8"

        ) as f:

            self.data = json.load(f)

    def get(

        self,

        *keys,

        default=None

    ):

        value = self.data

        for key in keys:

            if not isinstance(value, dict):

                return default

            value = value.get(key)

            if value is None:

                return default

        return value