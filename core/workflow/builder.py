from core.workflow.node import WorkflowNode


class WorkflowBuilder:
    """
    Build workflow graph.
    """

    def __init__(self):
        self.nodes = {}
        self._order = []

    def add(self, node: WorkflowNode):
        self.nodes[node.id] = node
        if node.id not in self._order:
            self._order.append(node.id)
        return self

    def node(self, node_id):
        node = WorkflowNode(node_id)
        self.add(node)
        return node

    def connect(self, source, target):
        self.nodes[source].next.append(target)
        return self

    def get(self, node_id):
        return self.nodes[node_id]

    def all(self):
        return [self.nodes[nid] for nid in self._order]

    def build(self):
        return self

    def start(self):
        for node in self.all():
            if not node.depends:
                return node
        return None
