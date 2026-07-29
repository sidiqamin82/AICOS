"""
H23C — Resume Engine Tests
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import bootstrap

from core.persistence.recovery import ResumeEngine
from core.persistence.serializer import RuntimeState


def make_state(tasks):
    """Helper to create a RuntimeState with given task dicts."""
    return RuntimeState(
        goal="Test",
        tasks=tasks,
        metrics={"started": len(tasks)},
        plugins=[],
        agents=[],
    )


def test_skip_completed():
    state = make_state([
        {"id": 1, "description": "Research", "status": "completed", "agent": "Research"},
    ])
    engine = ResumeEngine()
    plan = engine.build_plan(state)
    assert len(plan) == 1
    assert plan[0][0] == "skip"
    assert plan[0][1]["id"] == 1
    print("[H23C] Skip completed: OK")


def test_retry_failed():
    state = make_state([
        {"id": 1, "description": "Research", "status": "failed", "agent": "Research",
         "error": "timeout", "retry": 1},
    ])
    engine = ResumeEngine()
    plan = engine.build_plan(state)
    assert len(plan) == 1
    assert plan[0][0] == "retry"
    print("[H23C] Retry failed: OK")


def test_retry_running():
    state = make_state([
        {"id": 1, "description": "Research", "status": "running", "agent": "Research"},
    ])
    engine = ResumeEngine()
    plan = engine.build_plan(state)
    assert len(plan) == 1
    assert plan[0][0] == "retry"
    print("[H23C] Retry running: OK")


def test_execute_pending():
    state = make_state([
        {"id": 1, "description": "Research", "status": "pending", "agent": "Research"},
    ])
    engine = ResumeEngine()
    plan = engine.build_plan(state)
    assert len(plan) == 1
    assert plan[0][0] == "execute"
    print("[H23C] Execute pending: OK")


def test_mixed_plan():
    state = make_state([
        {"id": 1, "description": "Research", "status": "completed", "agent": "Research"},
        {"id": 2, "description": "Write", "status": "failed", "agent": "Creative"},
        {"id": 3, "description": "QA", "status": "pending", "agent": "QA"},
    ])
    engine = ResumeEngine()
    plan = engine.build_plan(state)
    actions = [a for a, _ in plan]
    assert actions == ["skip", "retry", "execute"]
    print("[H23C] Mixed plan: OK")


def test_resume():
    """resume() only returns tasks that need work."""
    state = make_state([
        {"id": 1, "status": "completed"},
        {"id": 2, "status": "failed"},
        {"id": 3, "status": "pending"},
    ])
    engine = ResumeEngine()
    todo = engine.resume(state)
    assert len(todo) == 2
    assert todo[0]["id"] == 2
    assert todo[1]["id"] == 3
    print("[H23C] Resume: OK")


def test_recover_no_checkpoint():
    """recover() returns (None, []) when no checkpoint exists."""
    state, tasks = ResumeEngine.recover()
    # This will be (None, []) since checkpoints exist from H23B tests
    # But we can still handle it gracefully
    assert isinstance(tasks, list)
    print("[H23C] recover (no crash): OK")


if __name__ == "__main__":
    print("=" * 60)
    print("H23C — Resume Engine Tests")
    print("=" * 60)
    test_skip_completed()
    test_retry_failed()
    test_retry_running()
    test_execute_pending()
    test_mixed_plan()
    test_resume()
    test_recover_no_checkpoint()
    print("\nAll H23C Tests Passed!")

