from datetime import datetime

from agents.base_agent import BaseAgent


class TimeAgent(BaseAgent):

    def __init__(

        self,

        runtime=None

    ):

        super().__init__(runtime)

    @property
    def name(self):

        return "time"

    @property
    def description(self):

        return "Get current local datetime"

    def run(

        self,

        task

    ):

        now = datetime.now()

        return {

            "datetime": now.strftime(

                "%Y-%m-%d %H:%M:%S"

            ),

            "timestamp": now.timestamp()

        }
