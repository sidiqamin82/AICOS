"""
H22B — Execution Timeline

Visualizes task execution durations using ASCII bars.
Supports export to JSON for external rendering.
"""

import json


class ExecutionTimeline:
    """
    Generates timeline visualization from tracer data.

    Usage:
        timeline = ExecutionTimeline(tracer)
        print(timeline.render())
        timeline.export_json("timeline.json")
    """

    def __init__(self, tracer=None):
        self.tracer = tracer

    def render(self, tasks=None):
        """
        Render timeline as ASCII bar chart.

        Args:
            tasks: Optional list of Task objects with .id, .agent, .status

        Returns:
            ASCII string with timing bars.
        """
        tracer_data = {}
        if self.tracer is not None:
            tracer_data = self.tracer.report()
        elif tasks is not None:
            for t in tasks:
                tracer_data[t.id] = {
                    "start": 0,
                    "end": 0,
                    "duration": getattr(t, '_duration', 0),
                    "status": t.status,
                    "retry": getattr(t, 'retry', 0)
                }

        if not tracer_data:
            return "[No timing data]"

        agent_map = {}
        if tasks:
            for t in tasks:
                agent_map[t.id] = t.agent or f"Task {t.id}"

        durations = [d.get("duration", 0) or 0 for d in tracer_data.values()]
        max_dur = max(durations) if durations else 1
        bar_width = 30

        lines = ["Execution Timeline", "=" * 50]

        for task_id, trace in sorted(tracer_data.items()):
            label = agent_map.get(task_id, f"Task {task_id}")
            dur = trace.get("duration", 0) or 0
            status = trace.get("status", "?")
            retry = trace.get("retry", 0)
            bar_len = max(1, int((dur / max_dur) * bar_width)) if max_dur > 0 else 1

            bar = "#" * bar_len
            retry_str = f" (retry={retry})" if retry else ""
            status_icon = "[OK]" if status == "completed" else "[FAIL]" if status == "failed" else "[-]"

            lines.append(f"  {status_icon} {label:<12s} {bar} {dur:.2f}s{retry_str}")

        return "\n".join(lines)

    def export_json(self, filepath=None):
        """
        Export timeline data as JSON.

        Args:
            filepath: Optional file path to write JSON.

        Returns:
            dict of timeline data.
        """
        if self.tracer is None:
            data = {}
        else:
            data = self.tracer.report()

        if filepath:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2)
            print(f"[Timeline] Exported to {filepath}")

        return data
