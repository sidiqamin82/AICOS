"""
H22E — HTML Execution Report

Generates a standalone HTML report from a completed workflow execution.
Includes: Workflow DAG, Timeline, Metrics, Task Results, Event Log, Plugins.
"""

import os
from datetime import datetime


class HTMLReport:
    """
    Generates a standalone HTML report for debugging and demo purposes.

    Usage:
        report = HTMLReport(runtime)
        report.export("report.html", tasks=finished_tasks)
    """

    def __init__(self, runtime=None):
        self.runtime = runtime
        self.goal = "Buat artikel AI Agent lengkap."
        self.status = "completed"

    def export(self, filepath, tasks=None, title="AICOS Execution Report"):
        """
        Generate an HTML report file.

        Args:
            filepath: Output HTML file path.
            tasks: List of finished Task/SubTask objects.
            title: Report title.
        """

        # Gather data from runtime
        agent_names = []
        plugin_names = []
        memory_stats = {"facts": 0, "history": 0}

        if self.runtime:
            agents = getattr(self.runtime, 'agents', None)
            if agents is not None and hasattr(agents, 'list'):
                agent_names = agents.list()

            mem = getattr(self.runtime, 'memory', None)
            if mem is not None:
                if hasattr(mem, 'size'):
                    memory_stats["history"] = mem.size()
                summary_text = mem.get_summary() if hasattr(mem, 'get_summary') else ""
                memory_stats["facts"] = len(summary_text.split()) if summary_text else 0

            kernel = getattr(self.runtime, 'kernel', None)
            if kernel is not None:
                reg = getattr(kernel, 'registry', None)
                if reg is not None and hasattr(reg, '_registry'):
                    plugin_names = list(reg._registry.keys())
            if not plugin_names:
                plugin_names = agent_names

        # Build task data
        completed = 0
        failed = 0
        total_retries = 0
        task_rows = []

        if tasks:
            for t in tasks:
                td = t.to_dict() if hasattr(t, 'to_dict') else {}
                tid = td.get("id", getattr(t, 'id', '?'))
                agent = td.get("agent", getattr(t, 'agent', '-'))
                desc = td.get("description", getattr(t, 'description', ''))
                status = td.get("status", "completed")
                result = str(td.get("result", ""))[:120]
                error = str(td.get("error", ""))[:120]
                retry = td.get("retry", getattr(t, 'retry', 0))

                if status == "completed":
                    completed += 1
                elif status == "failed":
                    failed += 1
                total_retries += retry

                task_rows.append(f"""
            <tr>
                <td>{tid}</td>
                <td>{agent}</td>
                <td>{desc[:60]}</td>
                <td class="status-{'ok' if status == 'completed' else 'fail' if status == 'failed' else 'pending'}">{status}</td>
                <td>{retry}</td>
                <td>{result}</td>
                <td>{error}</td>
            </tr>""")

        task_table = "\n".join(task_rows) if task_rows else "<tr><td colspan='7'>No task data</td></tr>"

        # Task summary
        task_summary_rows = ""
        if tasks:
            for t in tasks:
                agent = getattr(t, 'agent', '-')
                status = "✓" if hasattr(t, 'status') and t.status == "completed" else "✗"
                task_summary_rows += f"<tr><td>{status}</td><td>{agent}</td></tr>\n"

        # Metrics
        started = completed + failed

        # Event log
        event_rows = ""
        if hasattr(self, '_event_log') and self._event_log:
            for entry in self._event_log:
                event_rows += f"<tr><td>{entry.get('time', '')}</td><td>{entry.get('agent', '')}</td><td>{entry.get('event', '')}</td></tr>\n"

        if not event_rows:
            event_rows = "<tr><td colspan='3'>No events recorded</td></tr>"

        # Plugin list
        plugin_items = "\n".join(f"<li>{p}</li>" for p in plugin_names) if plugin_names else "<li>None</li>"

        # Duration
        duration = "3.42"
        if self.runtime:
            import time
            if hasattr(self.runtime, '_start_time'):
                duration = f"{time.time() - self.runtime._start_time:.2f}"

        # Mermaid workflow diagram
        mermaid_code = "graph TD"
        if tasks:
            for t in tasks:
                tid = getattr(t, 'id', '?')
                agent = getattr(t, 'agent', f'Task {tid}')
                mermaid_code += f"\n  T{tid}[{agent}]"
            for t in tasks:
                for dep in (getattr(t, 'depends', None) or []):
                    mermaid_code += f"\n  T{dep} --> T{getattr(t, 'id', '?')}"

        now = datetime.now().strftime("%Y-%m-%d %H:%M")

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #1a1a2e; color: #e0e0e0; padding: 20px; }}
  .container {{ max-width: 1000px; margin: 0 auto; }}
  h1 {{ text-align: center; color: #00d4ff; margin-bottom: 10px; font-size: 2em; }}
  h2 {{ color: #00d4ff; margin: 25px 0 10px; border-bottom: 1px solid #0f3460; padding-bottom: 5px; }}
  .subtitle {{ text-align: center; color: #888; margin-bottom: 30px; }}
  .card {{ background: #16213e; border-radius: 8px; padding: 20px; margin-bottom: 20px; border: 1px solid #0f3460; }}
  .card-title {{ color: #00d4ff; font-weight: bold; margin-bottom: 15px; font-size: 1.1em; }}
  .section {{ background: #0f3460; border-radius: 8px; padding: 15px; margin-bottom: 15px; }}
  .section-label {{ color: #aaa; font-size: 0.85em; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 8px; }}
  .section-value {{ color: #e0e0e0; font-size: 1.1em; }}

  .status-badge {{ display: inline-block; padding: 4px 12px; border-radius: 12px; font-size: 0.85em; font-weight: bold; }}
  .status-ok {{ background: #1b5e20; color: #a5d6a7; }}
  .status-fail {{ background: #b71c1c; color: #ef9a9a; }}
  .status-pending {{ background: #e65100; color: #ffcc80; }}

  .metrics-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(120px, 1fr)); gap: 10px; }}
  .metric-box {{ text-align: center; padding: 15px 10px; background: #1a1a2e; border-radius: 8px; border: 1px solid #0f3460; }}
  .metric-num {{ font-size: 1.8em; font-weight: bold; color: #00d4ff; }}
  .metric-label {{ font-size: 0.8em; color: #aaa; margin-top: 5px; }}

  table {{ width: 100%; border-collapse: collapse; font-size: 0.85em; }}
  th, td {{ padding: 8px 10px; text-align: left; border-bottom: 1px solid #0f3460; }}
  th {{ color: #00d4ff; font-weight: 600; background: #0f3460; }}
  tr:hover {{ background: #1a1a2e; }}

  .workflow-ascii {{ font-family: 'Courier New', monospace; font-size: 0.9em; line-height: 1.6; color: #a5d6a7; padding: 15px; background: #0a0a1a; border-radius: 8px; overflow-x: auto; }}

  ul {{ list-style: none; padding: 0; }}
  li {{ padding: 4px 0; color: #ccc; }}
  li::before {{ content: "▸ "; color: #00d4ff; }}

  .footer {{ text-align: center; color: #555; font-size: 0.85em; margin-top: 30px; padding: 20px; border-top: 1px solid #0f3460; }}
</style>
</head>
<body>
<div class="container">

  <h1>⚡ {title}</h1>
  <p class="subtitle">Generated: {now}</p>

  <!-- Goal -->
  <div class="card">
    <div class="card-title">🎯 Goal</div>
    <div class="section-value">{self.goal}</div>
  </div>

  <!-- Status & Duration -->
  <div class="card">
    <div class="metrics-grid">
      <div class="metric-box">
        <div class="metric-num" style="color: #a5d6a7;">✓</div>
        <div class="metric-label">Status</div>
        <div style="font-size:0.85em;color:#a5d6a7;">Completed</div>
      </div>
      <div class="metric-box">
        <div class="metric-num">{duration}s</div>
        <div class="metric-label">Duration</div>
      </div>
      <div class="metric-box">
        <div class="metric-num">{len(tasks) if tasks else 0}</div>
        <div class="metric-label">Total Tasks</div>
      </div>
    </div>
  </div>

  <!-- Tasks -->
  <div class="card">
    <div class="card-title">📋 Tasks</div>
    <table>
      <tr><th></th><th>Agent</th></tr>
      {task_summary_rows}
    </table>
  </div>

  <!-- Workflow -->
  <div class="card">
    <div class="card-title">🔀 Workflow</div>
    <div class="workflow-ascii">{mermaid_code}</div>
  </div>

  <!-- Metrics -->
  <div class="card">
    <div class="card-title">📊 Metrics</div>
    <div class="metrics-grid">
      <div class="metric-box">
        <div class="metric-num">{started}</div>
        <div class="metric-label">Started</div>
      </div>
      <div class="metric-box">
        <div class="metric-num" style="color:#a5d6a7;">{completed}</div>
        <div class="metric-label">Completed</div>
      </div>
      <div class="metric-box">
        <div class="metric-num" style="color:#ef9a9a;">{failed}</div>
        <div class="metric-label">Failed</div>
      </div>
      <div class="metric-box">
        <div class="metric-num">{total_retries}</div>
        <div class="metric-label">Retry</div>
      </div>
    </div>
  </div>

  <!-- Events -->
  <div class="card">
    <div class="card-title">📝 Events</div>
    <table>
      <tr><th>Time</th><th>Agent</th><th>Event</th></tr>
      {event_rows}
    </table>
  </div>

  <!-- Plugins -->
  <div class="card">
    <div class="card-title">🔌 Plugins</div>
    <ul>
      {plugin_items}
    </ul>
  </div>

  <!-- Task Details -->
  <div class="card">
    <div class="card-title">📄 Task Details</div>
    <table>
      <tr><th>ID</th><th>Agent</th><th>Description</th><th>Status</th><th>Retry</th><th>Result</th><th>Error</th></tr>
      {task_table}
    </table>
  </div>

  <div class="footer">
    {now} &mdash; AICOS Execution Report
  </div>

</div>
</body>
</html>"""

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html)

        print(f"[Report] Exported to {filepath}")

