import bootstrap

from core.events.bus import EventBus
from core.events.metrics import MetricsCollector

bus = EventBus()

metrics = MetricsCollector()

bus.subscribe("task_started", metrics)
bus.subscribe("task_completed", metrics)
bus.subscribe("task_failed", metrics)
bus.subscribe("task_retry", metrics)

bus.emit("task_started")
bus.emit("task_started")

bus.emit("task_retry")

bus.emit("task_completed")

bus.emit("task_failed")

print(metrics.summary())

print("Metrics OK")

