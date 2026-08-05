import subprocess


class TerminalTool:

    def run(

        self,

        command,

        cwd=None,

        timeout=60,

    ):

        result = subprocess.run(

            command,

            shell=True,

            cwd=cwd,

            capture_output=True,

            text=True,

            timeout=timeout,

        )

        return {

            "returncode": result.returncode,

            "stdout": result.stdout,

            "stderr": result.stderr,

        }