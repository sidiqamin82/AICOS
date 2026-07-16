class Router:

    def __init__(self):

        self.agents = {}

    def register(self, agent):

        self.agents[agent.role] = agent

    def get(self, role):

        return self.agents.get(role)