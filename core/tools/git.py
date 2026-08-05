import subprocess


class GitTool:

    def run(

        self,

        args,

        cwd=None,

    ):

        result = subprocess.run(

            ["git"] + args,

            cwd=cwd,

            capture_output=True,

            text=True,

        )

        return {

            "returncode": result.returncode,

            "stdout": result.stdout,

            "stderr": result.stderr,

        }

    def status(

        self,

        cwd=None,

    ):

        return self.run(

            ["status"],

            cwd,

        )

    def branch(

        self,

        cwd=None,

    ):

        return self.run(

            ["branch"],

            cwd,

        )

    def log(

        self,

        cwd=None,

    ):

        return self.run(

            ["log", "--oneline", "-5"],

            cwd,

        )