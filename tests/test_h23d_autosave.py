"""
H23D — Auto Snapshot Tests
"""

import sys, os, tempfile, shutil
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import bootstrap

from core.persistence.snapshot import AutoSnapshot
from core.persistence.checkpoint import CheckpointManager


class DummyTask:
    def __init__(self, id, status="completed"):
        self.id = id
        self.description = "test"
        self.agent = "Research"
        self.tool = None
        self.args = {}
        self.depends = []
        self.status = status
        self.result = "ok"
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
            return [DummyTask(1)]
    def __init__(self):
        self.planner = self.Inner()
        self._finished = []


class DummyBus:
    class M:
        def summary(self): return {"started": 1, "completed": 1}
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
    def __init__(self): self.plugins = {"Research": {}}

class DummyAgents:
    def list(self): return ["Research"]


class DummyRuntime:
    def __init__(self):
        self.goal = "test"
        self.planner = DummyPlanner()
        self.bus = DummyBus()
        self.memory = DummyMem()
        self.plugin_loader = DummyPL()
        self.agents = DummyAgents()
        self.kernel = None


# -------------------------------------------------

def test_snapshot_created():
    """Manual snapshot creates numbered checkpoints."""
    snap = AutoSnapshot(DummyRuntime(), keep=10)
    before = len(snap._manager.list())
    snap.snapshot()
    after = len(snap._manager.list())
    assert after > before
    print("[H23D] Manual snapshot: OK")


def test_on_task_complete():
    """on_task_complete triggers snapshot when enabled."""
    runtime = DummyRuntime()
    snap = AutoSnapshot(runtime, on_task=True, keep=10)

    before = len(snap._manager.list())
    snap.on_task_complete()
    after = len(snap._manager.list())
    assert after > before
    print("[H23D] on_task_complete: OK")


def test_on_task_complete_disabled():
    """on_task_complete does nothing when disabled."""
    runtime = DummyRuntime()
    snap = AutoSnapshot(runtime, on_task=False)

    before = len(snap._manager.list())
    snap.on_task_complete()
    after = len(snap._manager.list())
    assert after == before
    print("[H23D] on_task_complete disabled: OK")


def test_status():
    """status() returns configuration."""
    runtime = DummyRuntime()
    snap = AutoSnapshot(runtime, interval=30, on_task=True, keep=5)
    st = snap.status()
    assert st["interval"] == 30
    assert st["on_task"] is True
    assert st["keep"] == 5
    assert st["running"] is False
    print("[H23D] status: OK")


def test_delete_old():
    """Snapshot auto-cleans old checkpoints."""
    runtime = DummyRuntime()
    snap = AutoSnapshot(runtime, keep=10)

    snap.snapshot()
    snap.snapshot()
    snap.snapshot()
    snap.snapshot()

    snap._manager.delete_old(keep=2)
    assert len(snap._manager.list()) <= 2
    print("[H23D] delete_old: OK")


if __name__ == "__main__":
    print("=" * 60)
    print("H23D — Auto Snapshot Tests")
    print("=" * 60)
    test_snapshot_created()
    test_on_task_complete()
    test_on_task_complete_disabled()
    test_status()
    test_delete_old()
    print("\nAll H23D Tests Passed!")
