from datetime import datetime


class Logger:

    def log(

        self,

        level,

        source,

        message

    ):

        now = datetime.now().strftime(

            "%H:%M:%S"

        )

        print(

            f"[{now}] [{level:^5}] [{source}] {message}"

        )

    def info(

        self,

        source,

        message

    ):

        self.log(

            "INFO",

            source,

            message

        )

    def warning(

        self,

        source,

        message

    ):

        self.log(

            "WARN",

            source,

            message

        )

    def error(

        self,

        source,

        message

    ):

        self.log(

            "ERROR",

            source,

            message

        )