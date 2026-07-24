from __future__ import annotations

import json
from datetime import datetime


class RuntimeDashboard:
    """
    Dashboard sederhana untuk monitoring runtime AICOS.
    """

    def __init__(
        self,
        metrics=None,
        tracer=None,
        plugins=None,
        memory=None,
        event_log=None,
        agents=None,
    ):
        self.metrics = metrics
        self.tracer = tracer
        self.plugins = plugins or []
        self.memory = memory
        self.agents = agents or []
        self._event_log = event_log or []
        self._bus = None

    def connect(self, bus):
        """
        Hubungkan dashboard ke EventBus.
        Semua event dari bus akan otomatis direkam.
        """
        self._bus = bus

        def on_event(event):
            agent = event.payload.get("agent", "-")
            self.add_event(event.name, agent)

        bus.subscribe("*", on_event)

    # ==========================================================
    # SUMMARY
    # ==========================================================

    def summary(self) -> str:
        lines = []
        lines.append("=" * 50)
        lines.append("AICOS DASHBOARD")
        lines.append("=" * 50)

        # ---------------- Metrics ----------------

        lines.append("")
        lines.append("Metrics")
        lines.append("-" * 50)

        if self.metrics:

            if hasattr(self.metrics, "summary"):
                m = self.metrics.summary()
            elif hasattr(self.metrics, "report"):
                m = self.metrics.report()
            else:
                m = {}

            for k, v in m.items():
                lines.append(f"  {k:12}: {v}")

        else:
            lines.append("  No metrics")

        # ---------------- Agents ----------------

        lines.append("")
        lines.append("Agents")
        lines.append("-" * 50)

        if self.agents:
            for agent in self.agents:
                lines.append(f"  • {agent}")
        else:
            lines.append("  No agents")

        # ---------------- Plugins ----------------

        lines.append("")
        lines.append("Plugins")
        lines.append("-" * 50)

        if self.plugins:
            for plugin in self.plugins:
                lines.append(f"  • {plugin}")
        else:
            lines.append("  No plugins")

        # ---------------- Memory ----------------

        lines.append("")
        lines.append("Memory")
        lines.append("-" * 50)

        if self.memory:

            facts = 0
            history = 0

            if hasattr(self.memory, "facts"):
                facts = len(self.memory.facts)

            if hasattr(self.memory, "history"):
                history = len(self.memory.history)

            if hasattr(self.memory, "persistent_history"):
                try:
                    history = len(self.memory.persistent_history())
                except Exception:
                    pass

            lines.append(f"  Facts   : {facts}")
            lines.append(f"  History : {history}")

        else:
            lines.append("  No memory")

        # ---------------- Tracer ----------------

        lines.append("")
        lines.append("Tracer")
        lines.append("-" * 50)

        if self.tracer:

            if hasattr(self.tracer, "traces"):
                traces = self.tracer.traces
            elif hasattr(self.tracer, "report"):
                traces = self.tracer.report()
            else:
                traces = {}

            lines.append(f"  Tasks : {len(traces)}")

        else:
            lines.append("  No tracer")

        # ---------------- Events ----------------

        lines.append("")
        lines.append("Events")
        lines.append("-" * 50)
        lines.append(f"  Total events : {len(self._event_log)}")

        return "\n".join(lines)

    # ==========================================================
    # JSON
    # ==========================================================

    def export_json(self):

        data = {
            "timestamp": datetime.now().isoformat(),
            "plugins": self.plugins,
            "agents": self.agents,
            "events": len(self._event_log),
        }

        if self.metrics:

            if hasattr(self.metrics, "summary"):
                data["metrics"] = self.metrics.summary()

            elif hasattr(self.metrics, "report"):
                data["metrics"] = self.metrics.report()

        if self.tracer:

            if hasattr(self.tracer, "report"):
                data["traces"] = self.tracer.report()

            elif hasattr(self.tracer, "traces"):
                data["traces"] = self.tracer.traces

        return data

    def save_json(self, path):

        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.export_json(), f, indent=4)

    # ==========================================================
    # EVENTS
    # ==========================================================

    def add_event(self, event_name, agent="-"):

        self._event_log.append(
            {
                "time": datetime.now().strftime("%H:%M:%S"),
                "event": event_name,
                "agent": agent,
            }
        )

    def export_events(self, path):
        """
        Export event log ke file JSON.

        Args:
            path: Path file untuk menyimpan event log.
        """
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self._event_log, f, indent=4)

    def watch(self, max_events=10):

        if not self._event_log:
            return "[No events recorded]"

        recent = self._event_log[-max_events:]

        lines = []
        lines.append("Live Event Stream")
        lines.append("-" * 50)

        for entry in recent:
            lines.append(
                f"  {entry['time']}  {entry['agent']}  {entry['event']}"
            )

        lines.append("-" * 50)
        lines.append(f"  Total events: {len(self._event_log)}")

        return "\n".join(lines)

