"""
H22B — Execution Timeline Tests
"""

import sys
import os
import time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import bootstrap

from core.dashboard.timeline import ExecutionTimeline
from core.events.tracer import WorkflowTracer
from core.events.event import Event
from core.planner.task import Task


def test_timeline_render_with_tracer():
    tracer = WorkflowTracer()
    timeline = ExecutionTimeline(tracer)
    t1 = Task(1, "Research", agent="Research")
    t2 = Task(2, "Write article", agent="Creative")
    tracer(Event(name="task_started", payload={"task": t1}))
    time.sleep(0.05)
    tracer(Event(name="task_completed", payload={"task": t1}))
    tracer(Event(name="task_started", payload={"task": t2}))
    time.sleep(0.08)
    tracer(Event(name="task_completed", payload={"task": t2}))
    output = timeline.render(tasks=[t1, t2])
    print("\n=== Timeline ===")
    print(output)
    assert "Research" in output
    assert "Creative" in output
    assert "█" in output
    print("[H22B] Render with tracer: OK")


def test_timeline_export_json():
    tracer = WorkflowTracer()
    timeline = ExecutionTimeline(tracer)
    t1 = Task(1, "Research", agent="Research")
    tracer(Event(name="task_started", payload={"task": t1}))
    time.sleep(0.02)
    tracer(Event(name="task_completed", payload={"task": t1}))
    data = timeline.export_json()
    assert isinstance(data, dict)
    assert 1 in data
    print("[H22B] JSON export: OK")


def test_timeline_no_data():
    timeline = ExecutionTimeline()
    output = timeline.render()
    assert "[No timing data]" in output
    print("[H22B] No data handling: OK")


if __name__ == "__main__":
    print("=" * 60)
    print("H22B — Execution Timeline Tests")
    print("=" * 60)
    test_timeline_render_with_tracer()
    test_timeline_export_json()
    test_timeline_no_data()
    print("\nAll H22B Tests Passed!")
