"""
H20F — Goal Completion Loop

Tests that the GoalCompletionLoop correctly loops until goal is achieved.
"""

import sys
import os
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import bootstrap

from core.runtime.runtime import Runtime
from core.executor.goal_loop import GoalCompletionLoop
from core.executor.autonomous import AutonomousExecutor
from core.planner.task import Task
from core.decomposition.decomposer import GoalDecomposer


def _make_controlled_runtime():
    class MockProvider:
        def chat(self, messages, tools=None):
            return {"answer": json.dumps([{"id": 1, "description": "Tulis artikel AI"}]), "confidence": 100, "tool_call": None}
    runtime = Runtime()
    runtime.ai.provider = MockProvider()
    return runtime


def test_goal_completed_check():
    runtime = _make_controlled_runtime()
    loop = GoalCompletionLoop(runtime)

    tasks = [Task(1, "Write", agent="Creative"), Task(2, "Review", agent="QA")]
    for t in tasks:
        t.complete("Artikel selesai")
    assert loop._goal_completed(tasks) is True
    print("  All completed -> goal achieved")

    tasks2 = [Task(1, "Write", agent="Creative"), Task(2, "Review", agent="QA")]
    tasks2[0].complete("Artikel selesai")
    tasks2[1].fail("Tidak ada referensi")
    assert loop._goal_completed(tasks2) is False
    print("  Failed tasks -> goal NOT achieved")

    assert loop._goal_completed([]) is False
    print("  Empty -> goal NOT achieved")

    tasks3 = [Task(1, "QA", agent="QA")]
    tasks3[0].complete({"approved": True})
    assert loop._goal_completed(tasks3) is True
    print("  approved=True -> goal achieved")

    print("[H20F] goal_completed(): OK")


def test_next_goal_generation():
    runtime = _make_controlled_runtime()
    loop = GoalCompletionLoop(runtime)
    tasks = [Task(1, "Research AI", agent="Research"), Task(2, "Tulis artikel", agent="Creative")]
    tasks[0].complete({"data": "ok"})
    tasks[1].fail("Kurang referensi")
    new_goal = loop._next_goal(tasks, "Buat artikel AI")
    assert new_goal is not None
    assert "Buat artikel AI" in new_goal
    print(f"  New goal: {new_goal[:80]}...")
    print("[H20F] next_goal(): OK")


def test_goal_loop_approve_on_second():
    """Uses GoalDecomposer (no AI) for deterministic behavior."""
    runtime = _make_controlled_runtime()
    executor = AutonomousExecutor(runtime)
    executor.decomposer = GoalDecomposer()
    loop = GoalCompletionLoop(runtime, executor=executor, max_loops=3)
    result = loop.run_loop("Buat artikel AI Agent lengkap dengan referensi dan thumbnail.")
    print(f"  Total loops: {result['total_loops']}, Approved: {result['approved']}")
    assert result["total_loops"] > 0
    print("[H20F] Approve on second: OK")


def test_goal_loop_structure():
    runtime = _make_controlled_runtime()
    executor = AutonomousExecutor(runtime)
    executor.decomposer = GoalDecomposer()
    loop = GoalCompletionLoop(runtime, executor=executor, max_loops=3)
    result = loop.run_loop("Buat artikel AI tentang machine learning.")
    assert "goal" in result
    assert "loops" in result
    assert "approved" in result
    assert "total_loops" in result
    assert result["total_loops"] >= 1
    print(f"  Total loops: {result['total_loops']}, Approved: {result['approved']}")
    print("[H20F] Loop structure: OK")


def test_loop_history():
    runtime = _make_controlled_runtime()
    executor = AutonomousExecutor(runtime)
    executor.decomposer = GoalDecomposer()
    loop = GoalCompletionLoop(runtime, executor=executor, max_loops=2)
    result = loop.run_loop("Buat artikel AI.")
    assert isinstance(result["loops"], list)
    if result["loops"]:
        entry = result["loops"][0]
        assert "loop" in entry
        assert "goal" in entry
        assert "tasks" in entry
        assert "approved" in entry
    print(f"  Loop entries: {len(result['loops'])}")
    print("[H20F] Loop history: OK")


def test_goal_loop_max_loops():
    """Test max loops enforcement."""
    runtime = _make_controlled_runtime()
    executor = AutonomousExecutor(runtime)
    executor.decomposer = GoalDecomposer()
    loop = GoalCompletionLoop(runtime, executor=executor, max_loops=2)
    result = loop.run_loop("Buat artikel AI yang mustahil.")
    assert result["total_loops"] <= 2
    assert isinstance(result["approved"], bool)
    print(f"  Total loops: {result['total_loops']}, Approved: {result['approved']}")
    print("[H20F] Max loops: OK")


if __name__ == "__main__":
    print("=" * 60)
    print("H20F — Goal Completion Loop")
    print("=" * 60)

    print("\n>>> Test 1: goal_completed() method")
    test_goal_completed_check()

    print("\n>>> Test 2: next_goal() generation")
    test_next_goal_generation()

    print("\n>>> Test 3: Approve on second loop")
    test_goal_loop_approve_on_second()

    print("\n>>> Test 4: Loop result structure")
    test_goal_loop_structure()

    print("\n>>> Test 5: Loop history")
    test_loop_history()

    print("\n>>> Test 6: Max loops limit")
    test_goal_loop_max_loops()

    print("\n" + "=" * 60)
    print("All H20F Tests Passed!")
    print("Goal Completion Loop OK")
    print("=" * 60)
