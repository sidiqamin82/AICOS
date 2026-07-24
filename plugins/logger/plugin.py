from core.plugin.sdk import subscribe


class LoggerPlugin:
    """Event plugin that logs task events."""

    def __init__(self):
        self.log = []

    @subscribe("task_started", "task_completed")
    def on_task_event(self, event):
        self.log.append({
            "event": event.name,
            "payload": event.payload
        })

    @subscribe("task_failed")
    def on_task_failed(self, event):
        self.log.append({
            "event": event.name,
            "payload": event.payload,
            "level": "ERROR"
        })
