"""
H23E — Recovery Engine Tests
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import bootstrap

from core.persistence.recovery import ResumeEngine
from core.persistence.serializer import RuntimeState
from core.persistence.checkpoint import CheckpointManager


class DummyTask:
    def __init__(self, id, status="pending"):
        self.id = id
        self.description = "test"
        self.agent = "Research"
        self.tool = None
        self.args = {}
        self.depends = []
        self.status = status
        self.result = "ok" if status == "completed" else None
        self.error = None
        self.retry = 0
        self.max_retry = 3
        self.review = None

    def to_dict(self):
        return {"id": self.id, "description": self.description, "agent": self.agent,
                "tool": self.tool, "args": self.args, "depends": self.depends,
                "status": self.status, "result": self.result, "error": self.error,
                "retry": self.retry, "max_retry": self.max_retry, "review": self.review}


class DummyPlanner:
    class Inner:
        def pending(self):
            return [DummyTask(1, "completed"), DummyTask(2, "pending"), DummyTask(3, "failed")]
    def __init__(self):
        self.planner = self.Inner()
        self._finished = []


class DummyBus:
    class M:
        def summary(self): return {"started": 3, "completed": 1, "failed": 1}
    def __init__(self):
        self._metrics = self.M()
        self._event_log = []


class DummyParallel:
    class T:
        def report(self): return {}
    def __init__(self):
        self.tracer = self.T()


class DummyMem:
    def persistent_history(self): return []
    def get_summary(self): return ""
    def size(self): return 0


class DummyPL:
    def __init__(self):
        self.plugins = {"Research": {}}


class DummyAgents:
    def list(self): return ["Research", "Creative", "QA"]


class DummyKernel:
    def list(self): return []


class DummyRuntime:
    def __init__(self):
        self.goal = "Buat artikel AI lengkap"
        self.planner = DummyPlanner()
        self.bus = DummyBus()
        self.memory = DummyMem()
        self.plugin_loader = DummyPL()
        self.agents = DummyAgents()
        self.kernel = DummyKernel()


# -------------------------------------------------

def test_recovery_saves_checkpoint():
    """Runtime can be saved and loaded back."""
    mgr = CheckpointManager()
    runtime = DummyRuntime()
    mgr.save(runtime)

    state = mgr.load_latest()
    assert state is not None
    assert "artikel" in state.goal
    print("[H23E] save/load cycle: OK")


def test_recovery_resume():
    """After crash, only unfinished tasks are returned."""
    mgr = CheckpointManager()
    runtime = DummyRuntime()
    mgr.save(runtime)

    state = mgr.load_latest()
    engine = ResumeEngine()
    todo = engine.resume(state)
    assert len(todo) > 0
    for t in todo:
        assert t["status"] in ("pending", "failed", "running")
    print(f"[H23E] Resume returns {len(todo)} tasks")
    print("[H23E] resume: OK")


def test_recovery_full():
    """Full recover() returns state and tasks."""
    state, tasks = ResumeEngine.recover()
    assert state is not None
    assert isinstance(tasks, list)
    for t in tasks:
        assert t["status"] in ("pending", "failed", "running")
    print(f"[H23E] Full recovery: {len(tasks)} tasks to resume")
    print("[H23E] recover: OK")


def test_recovery_checkpoint_metadata():
    """Checkpoint metadata is preserved."""
    mgr = CheckpointManager()
    runtime = DummyRuntime()
    mgr.save(runtime)

    state = mgr.load_latest()
    assert state.schema_version == 1
    assert state.runtime_version == "1.1.0"
    assert state.created_at is not None
    assert len(state.agents) > 0
    assert len(state.plugins) > 0
    print("[H23E] metadata preserved: OK")


def test_recovery_integration():
    """End-to-end: save runtime, load, resume tasks."""
    mgr = CheckpointManager()
    runtime = DummyRuntime()
    mgr.save(runtime)

    state = mgr.load_latest()
    engine = ResumeEngine()
    plan = engine.build_plan(state)

    actions = [a for a, _ in plan]
    assert "skip" in actions
    assert "retry" in actions or "execute" in actions
    print(f"[H23E] Plan actions: {actions}")
    print("[H23E] integration: OK")


if __name__ == "__main__":
    print("=" * 60)
    print("H23E — Recovery Engine Tests")
    print("=" * 60)
    test_recovery_saves_checkpoint()
    test_recovery_resume()
    test_recovery_full()
    test_recovery_checkpoint_metadata()
    test_recovery_integration()
    print("\nAll H23E Tests Passed!")

