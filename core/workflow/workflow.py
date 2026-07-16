class Workflow:

    def __init__(self):

        self.nodes = []

    def add(self, node):

        self.nodes.append(node)

    def get_nodes(self):

        return self.nodes