class AgentRouter:

    def __init__(self):

        self.routes = {}

    def register(

        self,

        keyword,

        agent

    ):

        self.routes[keyword.lower()] = agent

    def route(

        self,

        goal

    ):

        goal = goal.lower()

        for keyword, agent in self.routes.items():

            if keyword in goal:

                return agent

        return None

