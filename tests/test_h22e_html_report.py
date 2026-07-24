"""
H22E — HTML Execution Report Tests
"""

import sys
import os
import json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import bootstrap

from core.dashboard.report import HTMLReport
from core.decomposition.decomposer import SubTask


class DummyRuntime:
    """Minimal runtime stub untuk testing HTMLReport."""
    pass


def make_sample_tasks():
    """Create sample completed tasks."""
    tasks = [
        SubTask(1, "Research tentang AI", agent="Research"),
        SubTask(2, "Tulis artikel", agent="Creative"),
        SubTask(3, "Review dan QA", agent="QA"),
        SubTask(4, "Buat thumbnail", agent="Thumbnail"),
    ]
    tasks[1].depends = [1]
    tasks[2].depends = [2]
    tasks[3].depends = [2]
    for t in tasks:
        t.status = "completed"
    return tasks


def test_html_generated():
    """export() menghasilkan string HTML."""
    runtime = DummyRuntime()
    report = HTMLReport(runtime)
    path = "test_report.html"
    tasks = make_sample_tasks()
    report.export(path, tasks=tasks)

    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    assert "<!DOCTYPE html>" in content
    assert "AICOS Execution Report" in content
    print("[H22E] HTML generated: OK")


def test_file_exists():
    """File laporan benar-benar tersimpan di disk."""
    path = "test_report.html"
    assert os.path.exists(path)
    assert os.path.getsize(path) > 0
    print("[H22E] File exists: OK")


def test_metrics_rendered():
    """Metrics (started, completed, failed, retry) muncul di HTML."""
    with open("test_report.html", "r", encoding="utf-8") as f:
        content = f.read()

    assert "4" in content  # 4 tasks started
    assert "0" in content  # 0 failed
    print("[H22E] Metrics rendered: OK")


def test_tasks_rendered():
    """Nama-nama agent task muncul di HTML."""
    with open("test_report.html", "r", encoding="utf-8") as f:
        content = f.read()

    assert "Research" in content
    assert "Creative" in content
    assert "QA" in content
    assert "Thumbnail" in content
    print("[H22E] Tasks rendered: OK")


def test_events_rendered():
    """Section events ada di HTML."""
    with open("test_report.html", "r", encoding="utf-8") as f:
        content = f.read()

    assert "Events" in content
    assert "No events recorded" in content or "Time" in content
    print("[H22E] Events rendered: OK")


def test_workflow_rendered():
    """Workflow diagram/Mermaid code ada di HTML."""
    with open("test_report.html", "r", encoding="utf-8") as f:
        content = f.read()

    assert "T1" in content or "Workflow" in content
    print("[H22E] Workflow rendered: OK")


def test_plugins_section():
    """Section plugins ada di HTML."""
    with open("test_report.html", "r", encoding="utf-8") as f:
        content = f.read()

    assert "Plugins" in content
    print("[H22E] Plugins section: OK")


def test_goal_section():
    """Section goal ada di HTML."""
    with open("test_report.html", "r", encoding="utf-8") as f:
        content = f.read()

    assert "Goal" in content
    assert "Buat artikel" in content
    print("[H22E] Goal section: OK")


def test_timestamp_rendered():
    """Timestamp pembuatan laporan ada di HTML."""
    with open("test_report.html", "r", encoding="utf-8") as f:
        content = f.read()

    assert "Generated:" in content
    assert "AICOS Execution Report" in content
    print("[H22E] Timestamp rendered: OK")


# Cleanup after tests
import atexit


def cleanup():
    path = "test_report.html"
    if os.path.exists(path):
        os.remove(path)


atexit.register(cleanup)

if __name__ == "__main__":
    print("=" * 60)
    print("H22E — HTML Report Tests")
    print("=" * 60)

    test_html_generated()
    test_file_exists()
    test_metrics_rendered()
    test_tasks_rendered()
    test_events_rendered()
    test_workflow_rendered()
    test_plugins_section()
    test_goal_section()
    test_timestamp_rendered()

    cleanup()
    print("\nAll H22E Tests Passed!")

