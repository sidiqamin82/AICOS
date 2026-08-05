class WorkflowRunner:
    """
    Executes workflow nodes sequentially.

    Traverses the graph following `next` connections when present,
    falling back to insertion order when a node has no outgoing edge.
    """

    def __init__(self, builder):
        self.builder = builder

    def run(self, context=None):

        context = context or {}

        order = [node.id for node in self.builder.all()]

        node = self.builder.start()

        if node is None:
            return []

        idx = order.index(node.id)

        executed = []

        while node is not None:

            if node.condition:

                if not node.condition.evaluate(context):

                    if node.next:

                        node = self.builder.get(node.next[0])

                        idx = order.index(node.id)

                        continue

                    idx += 1

                    if idx >= len(order):

                        break

                    node = self.builder.get(order[idx])

                    continue

            executed.append(node.id)

            if node.loop:

                while node.loop.should_repeat(context):

                    executed.append(node.id)

                    context["loop"] = context.get(

                        "loop",

                        0,

                    ) + 1

            if node.next:

                node = self.builder.get(node.next[0])

                idx = order.index(node.id)

            else:

                idx += 1

                if idx >= len(order):

                    break

                node = self.builder.get(order[idx])

        return executed
