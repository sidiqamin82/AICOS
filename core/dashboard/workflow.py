"""
H22A — Workflow Graph

Visualizes DAG as ASCII tree and Mermaid format.
"""


class WorkflowGraph:
    """
    Generates visual representations of a task DAG.

    Usage:
        graph = WorkflowGraph()
        print(graph.visualize(tasks))
        print(graph.mermaid(tasks))
    """

    def visualize(self, tasks):
        """
        Generate ASCII tree visualization of the workflow DAG.

        Args:
            tasks: List of Task/SubTask objects with .id, .agent, .depends

        Returns:
            ASCII string showing the workflow tree.
        """
        if not tasks:
            return "[Empty workflow]"

        # Build adjacency: id -> list of downstream ids
        downstream = {t.id: [] for t in tasks}
        for t in tasks:
            for dep_id in (t.depends or []):
                if dep_id in downstream:
                    downstream[dep_id].append(t.id)

# Find root tasks (tasks with no dependencies)
        roots = [t for t in tasks if not (t.depends or [])]

        # Build agent map
        agent_map = {}
        for t in tasks:
            agent_map[t.id] = t.agent or f"Task {t.id}"

        # Collect branches
        lines = []
        visited = set()

        def walk(node_id, prefix, is_last, is_root=False):
            if node_id in visited:
                return
            visited.add(node_id)

            label = agent_map.get(node_id, f"Task {node_id}")
            children = downstream.get(node_id, [])

            if is_root:
                lines.append(f"  {label}")
            else:
                connector = "\\-- " if is_last else "+-- "
                lines.append(f"{prefix}{connector}{label}")

            for i, child in enumerate(children):
                child_is_last = (i == len(children) - 1)
                child_prefix = prefix + ("    " if is_last or is_root else "|   ")
                walk(child, child_prefix, child_is_last)

        for i, root in enumerate(roots):
            walk(root.id, "", True, is_root=True)
            if i < len(roots) - 1:
                lines.append("")

        return "\n".join(lines)

    def mermaid(self, tasks):
        """
        Generate Mermaid.js flowchart syntax.

        Args:
            tasks: List of Task/SubTask objects

        Returns:
            Mermaid Markdown string.
        """
        if not tasks:
            return "graph TD\n  A[No tasks]"

        lines = ["```mermaid", "graph TD"]

        # Node definitions
        for t in tasks:
            label = t.agent or f"Task {t.id}"
            safe_id = f"T{t.id}"
            lines.append(f"  {safe_id}[{label}]")

        # Edge definitions
        for t in tasks:
            for dep_id in (t.depends or []):
                lines.append(f"  T{dep_id} --> T{t.id}")

        lines.append("```")
        return "\n".join(lines)

    def export_json(self, tasks):
        """
        Export workflow structure as JSON.

        Returns:
            dict with nodes and edges.
        """
        nodes = []
        edges = []
        for t in tasks:
            label = t.agent or f"Task {t.id}"
            nodes.append({
                "id": t.id,
                "label": label,
                "agent": t.agent,
                "description": getattr(t, 'description', ''),
                "status": getattr(t, 'status', 'pending')
            })
            for dep_id in (t.depends or []):
                edges.append({
                    "from": dep_id,
                    "to": t.id
                })
        return {"nodes": nodes, "edges": edges}
