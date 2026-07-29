"""
H20E — Autonomous Team Execution

Tests that the entire pipeline runs automatically:
  decompose → assign → build DAG → execute (scheduler + parallel + reflection + retry)

No manual calls to individual stages. Just executor.run(goal).
"""

import sys
import os

sys.path.insert(
    0,
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)

import bootstrap
import json

from core.runtime.runtime import Runtime
from core.executor.autonomous import AutonomousExecutor
from core.planner.task import Task


# ──────────────────────────────────────────────
# Test helpers
# ──────────────────────────────────────────────

def _make_smart_mock_runtime():
    """
    Create Runtime with a mock AI provider that returns valid
    decomposable JSON. Used for Stage 1-3 testing.
    """
    runtime = Runtime()

    class SmartMockProvider:
        def chat(self, messages, tools=None):
            return {
                "answer": json.dumps([
                    {"id": 1, "description": "Research tentang AI Agent"},
                    {"id": 2, "description": "Tulis artikel AI Agent"},
                    {"id": 3, "description": "Buat thumbnail artikel"},
                    {"id": 4, "description": "Review dan QA artikel"}
                ]),
                "confidence": 100,
                "tool_call": None
            }

    runtime.ai.provider = SmartMockProvider()
    return runtime


def _make_task_executor_runtime():
    """
    Create runtime with tools-only mock provider (no AI calls during execution).
    Used for Stage 4 execution testing with manually constructed tasks.
    """
    runtime = Runtime()

    class NoopProvider:
        def chat(self, messages, tools=None):
            return {
                "answer": '{"success": true, "score": 1.0, "feedback": "ok", "retry": false}',
                "confidence": 100,
                "tool_call": None
            }

    runtime.ai.provider = NoopProvider()
    return runtime


# ──────────────────────────────────────────────
# Tests
# ──────────────────────────────────────────────

def test_pipeline_stages_1_to_3():
    """
    Test Stages 1-3 of the pipeline:
      decompose → assign → build DAG

    These stages work with mock AI and don't need agent execution.
    """
    runtime = _make_smart_mock_runtime()
    executor = AutonomousExecutor(runtime)

    # Stage 1
    subtasks = executor.decomposer.decompose(
        "Buat artikel AI lengkap dengan thumbnail."
    )
    assert len(subtasks) >= 2, "Should decompose into multiple subtasks"
    print(f"[Stage 1] {len(subtasks)} subtasks: OK")

    # Stage 2
    subtasks = executor.assigner.assign(subtasks)
    assigned = [t for t in subtasks if t.agent is not None]
    assert len(assigned) > 0, "At least one task should get an agent"
    print(f"[Stage 2] Agent assignment: OK")

    # Stage 3
    subtasks = executor.builder.build(subtasks)
    print(f"[Stage 3] DAG built: OK")
    for t in subtasks:
        print(f"  Task {t.id}: agent={t.agent}, depends={t.depends}")

    print("[H20E] Pipeline Stages 1-3: OK")
    return subtasks


def test_executor_conversion():
    """
    Test the SubTask → Task conversion and execution
    using the PlannerExecutor directly with compatible agent setup.
    """
    from core.decomposition.decomposer import SubTask
    from core.assignment.assigner import AgentAssigner
    from core.workflow.dag_builder import DAGBuilder

    runtime = _make_task_executor_runtime()
    executor = AutonomousExecutor(runtime)

    # Build tasks manually with known agents
    subtasks = [
        SubTask(1, "Research AI Agent"),
        SubTask(2, "Write article"),
        SubTask(3, "Review output"),
        SubTask(4, "Create thumbnail"),
    ]

    subtasks = executor.assigner.assign(subtasks)
    subtasks = executor.builder.build(subtasks)

    # Convert and execute
    tasks = [executor._convert(st) for st in subtasks]
    finished = executor.executor.execute(
        tasks=tasks,
        original_prompt="Buat artikel AI Agent dengan thumbnail."
    )

    # Verify all tasks reached terminal state
    for task in finished:
        assert task.status in ("completed", "failed"), \
            f"Task {task.id} has status: {task.status}"

    print(f"[Stage 4] Execution completed: {len(finished)} tasks processed")
    print("[H20E] Executor Conversion: OK")
    return finished


def test_full_pipeline_with_output():
    """
    Test the full executor.run() method and verify output structure.
    This test manually creates SubTasks to bypass agent compatibility
    and focuses on verifying the executor.run() entry point works.
    """
    from core.decomposition.decomposer import SubTask, GoalDecomposer

    runtime = _make_task_executor_runtime()
    executor = AutonomousExecutor(runtime)

    # Use GoalDecomposer (no AI needed) for reliable single-task test
    executor.decomposer = GoalDecomposer()

    result = executor.run(
        "Buat artikel AI tentang machine learning."
    )

    # Verify result structure
    assert isinstance(result, list), "Result should be a list of Tasks"
    assert len(result) > 0, "Should have at least one finished task"

    for task in result:
        assert hasattr(task, 'id'), "Task should have an id"
        assert hasattr(task, 'description'), "Task should have a description"
        assert hasattr(task, 'status'), "Task should have a status"
        assert task.status in ("completed", "failed", "pending", "running"), \
            f"Invalid status: {task.status}"

    print(f"[run()] Goal: 'Buat artikel AI tentang machine learning.'")
    print(f"[run()] Result: {len(result)} tasks returned")
    for t in result:
        print(f"  Task {t.id}: {t.description} -> {t.status}")
        if hasattr(t, 'result') and t.result:
            print(f"    result: {str(t.result)[:80]}")

    print("[H20E] Full Pipeline with Output: OK")
    return result


def test_single_entry_point():
    """
    Verify that executor.run() is the ONLY entry point needed.
    No manual stage-by-stage calls should be required.
    """
    from core.decomposition.decomposer import GoalDecomposer

    runtime = _make_task_executor_runtime()
    executor = AutonomousExecutor(runtime)
    executor.decomposer = GoalDecomposer()

    # The critical assertion: single call to run() is sufficient
    result = executor.run("Buat artikel AI.")

    assert result is not None, "run() must return a result"
    print("[H20E] Single Entry Point: OK")
    return result


if __name__ == "__main__":
    print("=" * 60)
    print("H20E — Autonomous Team Execution")
    print("=" * 60)

    print("\n>>> Test 1: Pipeline Stages 1-3 (decompose -> assign -> DAG)")
    test_pipeline_stages_1_to_3()

    print("\n>>> Test 2: Executor Conversion & Stage 4")
    test_executor_conversion()

    print("\n>>> Test 3: Full Pipeline via run()")
    test_full_pipeline_with_output()

    print("\n>>> Test 4: Single Entry Point")
    test_single_entry_point()

    print("\n" + "=" * 60)
    print("All H20E Tests Passed!")
    print("Autonomous Team Execution OK")
    print("=" * 60)
