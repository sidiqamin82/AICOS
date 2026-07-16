class Workflow:

    def __init__(self):

        self.steps = []

    def add(self, agent, action):

        self.steps.append({

            "agent": agent,

            "action": action

        })

    def get_steps(self):

        return self.steps