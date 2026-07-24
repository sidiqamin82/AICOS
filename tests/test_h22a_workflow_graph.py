"""
H22A — Workflow Graph Tests
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import bootstrap

from core.decomposition.decomposer import SubTask
from core.dashboard.workflow import WorkflowGraph


def make_sample_tasks():
    """Create tasks with manually set agents for deterministic testing."""
    tasks = [
        SubTask(1, "Research tentang AI", agent="Research"),
        SubTask(2, "Tulis artikel", agent="Creative"),
        SubTask(3, "Buat thumbnail", agent="Thumbnail"),
        SubTask(4, "Review dan QA", agent="QA"),
        SubTask(5, "Buat caption", agent="Caption"),
    ]
    # Set explicit dependencies matching DAGBuilder rules
    tasks[1].depends = [1]    # Creative depends on Research
    tasks[3].depends = [2]    # QA depends on Creative
    tasks[4].depends = [2]    # Caption depends on Creative
    return tasks


def test_visualize_ascii():
    tasks = make_sample_tasks()
    graph = WorkflowGraph()
    output = graph.visualize(tasks)
    print("\n=== ASCII Workflow Graph ===")
    print(output)
    assert "Research" in output
    assert "Creative" in output
    assert "Thumbnail" in output
    assert output.strip()
    print("[H22A] ASCII visualization: OK")


def test_mermaid():
    tasks = make_sample_tasks()
    graph = WorkflowGraph()
    output = graph.mermaid(tasks)
    print("\n=== Mermaid Diagram ===")
    print(output)
    assert "```mermaid" in output
    assert "graph TD" in output
    assert "-->" in output
    print("[H22A] Mermaid generation: OK")


def test_mermaid_edges():
    tasks = make_sample_tasks()
    graph = WorkflowGraph()
    output = graph.mermaid(tasks)
    # Edges should use task IDs (T1 --> T2, T2 --> T4, T2 --> T5)
    assert any("-->" in line for line in output.split("\n"))
    # Verify specific dependency edges exist
    assert "T1 --> T2" in output  # Research -> Creative
    assert "T2 --> T4" in output  # Creative -> QA
    assert "T2 --> T5" in output  # Creative -> Caption
    print("[H22A] Mermaid edges: OK")


def test_export_json():
    tasks = make_sample_tasks()
    graph = WorkflowGraph()
    data = graph.export_json(tasks)
    assert "nodes" in data
    assert "edges" in data
    assert len(data["nodes"]) == len(tasks)
    assert len(data["edges"]) > 0
    print(f"  Nodes: {len(data['nodes'])}, Edges: {len(data['edges'])}")
    print("[H22A] JSON export: OK")


def test_empty_workflow():
    graph = WorkflowGraph()
    assert "[Empty workflow]" in graph.visualize([])
    print("[H22A] Empty workflow: OK")


if __name__ == "__main__":
    print("=" * 60)
    print("H22A — Workflow Graph Tests")
    print("=" * 60)
    test_visualize_ascii()
    test_mermaid()
    test_mermaid_edges()
    test_export_json()
    test_empty_workflow()
    print("\nAll H22A Tests Passed!")
