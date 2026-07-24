"""
H22C — Runtime Dashboard Tests
"""

import sys
import os
import json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import bootstrap

from core.dashboard.dashboard import RuntimeDashboard


class DummyMetrics:
    def summary(self):
        return {
            "started": 5,
            "completed": 4,
            "failed": 1,
            "retried": 2,
        }


class DummyTracer:
    def report(self):
        return {
            1: {"duration": 1.2},
            2: {"duration": 0.8},
        }


class DummyMemory:
    def __init__(self):
        self.facts = ["name", "language"]
        self.history = ["hi", "hello", "bye"]


def test_summary():
    dashboard = RuntimeDashboard(
        metrics=DummyMetrics(),
        tracer=DummyTracer(),
        memory=DummyMemory(),
        plugins=["Research", "Creative", "QA"],
        agents=["Research", "Creative", "QA"],
    )

    dashboard.add_event("task_started", "Research")
    dashboard.add_event("task_completed", "Research")

    summary = dashboard.summary()

    assert "AICOS DASHBOARD" in summary
    assert "Metrics" in summary
    assert "Plugins" in summary
    assert "Agents" in summary
    print("[H22C] Summary: OK")


def test_export_json():
    dashboard = RuntimeDashboard(
        metrics=DummyMetrics(),
        tracer=DummyTracer(),
        memory=DummyMemory(),
        plugins=["Research", "Creative", "QA"],
        agents=["Research", "Creative", "QA"],
    )

    dashboard.add_event("task_started", "Research")
    dashboard.add_event("task_completed", "Research")

    data = dashboard.export_json()

    assert "metrics" in data
    assert "traces" in data
    assert len(data["traces"]) == 2
    assert "plugins" in data
    assert "agents" in data
    assert "timestamp" in data
    print("[H22C] JSON export: OK")


def test_save_json():
    dashboard = RuntimeDashboard(
        metrics=DummyMetrics(),
        tracer=DummyTracer(),
        memory=DummyMemory(),
        plugins=["Research"],
        agents=["Research"],
    )

    dashboard.add_event("task_started", "Research")

    dashboard.save_json("dashboard_test.json")

    with open("dashboard_test.json", encoding="utf-8") as f:
        saved = json.load(f)

    assert "metrics" in saved
    assert saved["plugins"] == ["Research"]
    assert saved["agents"] == ["Research"]
    assert saved["events"] == 1

    os.remove("dashboard_test.json")
    print("[H22C] Save JSON: OK")


def test_event_stream():
    dashboard = RuntimeDashboard(
        metrics=DummyMetrics(),
        tracer=DummyTracer(),
        memory=DummyMemory(),
        plugins=["Research", "Creative"],
        agents=["Research", "Creative"],
    )

    dashboard.add_event("task_started", "Research")
    dashboard.add_event("task_completed", "Research")
    dashboard.add_event("task_started", "Creative")

    events = dashboard.watch()

    assert "Live Event Stream" in events
    assert "Research" in events
    assert "Creative" in events
    assert "Total events: 3" in events
    print("[H22C] Event stream: OK")


def test_empty_dashboard():
    empty = RuntimeDashboard()
    summary = empty.summary()

    assert "No metrics" in summary
    assert "No plugins" in summary
    assert "No agents" in summary
    assert "No memory" in summary
    assert "No tracer" in summary
    print("[H22C] Empty dashboard: OK")


def test_empty_event_stream():
    assert "[No events recorded]" == RuntimeDashboard().watch()
    print("[H22C] Empty event stream: OK")


if __name__ == "__main__":
    print("=" * 60)
    print("H22C — Runtime Dashboard Tests")
    print("=" * 60)

    test_summary()
    test_export_json()
    test_save_json()
    test_event_stream()
    test_empty_dashboard()
    test_empty_event_stream()

    print("\nAll H22C Tests Passed!")
