from pathlib import Path


class FilesystemTool:

    def read(self, path):

        path = Path(path)

        return path.read_text(
            encoding="utf-8"
        )

    def write(

        self,

        path,

        content,

    ):

        path = Path(path)

        path.parent.mkdir(

            parents=True,

            exist_ok=True,

        )

        path.write_text(

            content,

            encoding="utf-8",

        )

        return True

    def append(

        self,

        path,

        content,

    ):

        path = Path(path)

        path.parent.mkdir(

            parents=True,

            exist_ok=True,

        )

        with open(

            path,

            "a",

            encoding="utf-8",

        ) as f:

            f.write(content)

        return True

    def exists(

        self,

        path,

    ):

        return Path(path).exists()

    def delete(

        self,

        path,

    ):

        path = Path(path)

        if path.exists():

            path.unlink()

            return True

        return False

    def list(

        self,

        folder,

    ):

        folder = Path(folder)

        if not folder.exists():

            return []

        return sorted(

            p.name

            for p in folder.iterdir()

        )