"""
H22D — Live Event Stream Tests

Mengintegrasikan RuntimeDashboard (H22C) dengan EventBus (H17)
sehingga event otomatis terekam tanpa add_event() manual.
"""

import sys
import os
import json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import bootstrap

from core.events.bus import EventBus
from core.dashboard.dashboard import RuntimeDashboard


def test_eventbus_integration():
    """Event dari EventBus otomatis masuk ke dashboard melalui wildcard '*'."""
    bus = EventBus()
    dashboard = RuntimeDashboard()
    dashboard.connect(bus)

    bus.emit("task_started", agent="Research", task=1)
    bus.emit("task_completed", agent="Research", task=1)
    bus.emit("task_started", agent="Creative", task=2)

    assert len(dashboard._event_log) == 3
    assert dashboard._event_log[0]["event"] == "task_started"
    assert dashboard._event_log[0]["agent"] == "Research"
    assert dashboard._event_log[1]["event"] == "task_completed"
    assert dashboard._event_log[1]["agent"] == "Research"
    assert dashboard._event_log[2]["event"] == "task_started"
    assert dashboard._event_log[2]["agent"] == "Creative"

    print("Research task_started")
    print("Research task_completed")
    print("Creative task_started")
    print("[H22D] EventBus integration: OK")


def test_event_recording():
    """Semua jenis event yang dipublikasikan ke bus terekam."""
    bus = EventBus()
    dashboard = RuntimeDashboard()
    dashboard.connect(bus)

    event_types = [
        "task_created",
        "task_started",
        "task_completed",
        "task_failed",
        "task_retry",
        "reflection_retry",
        "reflection_accept",
        "tool_called",
        "tool_finished",
        "planner_started",
        "planner_finished",
        "workflow_finished",
    ]

    for i, etype in enumerate(event_types):
        bus.emit(etype, agent="TestAgent", task=i)

    assert len(dashboard._event_log) == len(event_types)

    for entry in dashboard._event_log:
        assert entry["agent"] == "TestAgent"
        assert entry["time"] != ""

    print("[H22D] Event recording: OK")


def test_export_events_json():
    """export_events() menyimpan event log ke file JSON dengan format benar."""
    bus = EventBus()
    dashboard = RuntimeDashboard()
    dashboard.connect(bus)

    bus.emit("task_started", agent="Research", task=1)
    bus.emit("task_completed", agent="Research", task=1)
    bus.emit("task_started", agent="Creative", task=2)

    path = "events_test.json"
    dashboard.export_events(path)

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    assert isinstance(data, list)
    assert len(data) == 3
    assert data[0]["event"] == "task_started"
    assert data[0]["agent"] == "Research"
    assert "time" in data[0]
    assert data[1]["event"] == "task_completed"
    assert data[1]["agent"] == "Research"
    assert data[2]["event"] == "task_started"
    assert data[2]["agent"] == "Creative"

    os.remove(path)
    print("[H22D] JSON export: OK")


def test_watch_via_eventbus():
    """watch() menampilkan event yang masuk melalui EventBus."""
    bus = EventBus()
    dashboard = RuntimeDashboard()
    dashboard.connect(bus)

    bus.emit("task_started", agent="Research", task=1)
    bus.emit("task_completed", agent="Research", task=1)

    output = dashboard.watch()

    assert "Live Event Stream" in output
    assert "Research" in output
    assert "task_started" in output
    assert "task_completed" in output
    assert "Total events: 2" in output

    print("[H22D] Watch via EventBus: OK")


if __name__ == "__main__":
    print("=" * 60)
    print("H22D — Live Event Stream Tests")
    print("=" * 60)
    print()

    test_eventbus_integration()
    test_event_recording()
    test_export_events_json()
    test_watch_via_eventbus()

    print()
    print("All H22D Tests Passed!")

