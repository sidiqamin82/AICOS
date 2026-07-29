"""
H23B — Checkpoint Manager Tests
"""

import sys, os, tempfile, shutil
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import bootstrap

from core.persistence.checkpoint import CheckpointManager


class DummyTask:
    def __init__(self, id, description, agent="Research", status="pending"):
        self.id = id
        self.description = description
        self.agent = agent
        self.tool = None
        self.args = {}
        self.depends = []
        self.status = status
        self.result = None
        self.error = None
        self.retry = 0
        self.max_retry = 3
        self.review = None

    def to_dict(self):
        return {
            "id": self.id, "description": self.description,
            "agent": self.agent, "tool": self.tool,
            "args": self.args, "depends": self.depends,
            "status": self.status, "result": self.result,
            "error": self.error, "retry": self.retry,
            "max_retry": self.max_retry, "review": self.review,
        }


class DummyPlanner:
    class Inner:
        def pending(self):
            return [DummyTask(1, "Research", "Research", "completed")]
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
    def __init__(self):
        self.plugins = {"Research": {}}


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

def test_save_checkpoint():
    mgr = CheckpointManager()
    runtime = DummyRuntime()
    num_path, latest_path = mgr.save(runtime)
    assert os.path.exists(num_path)
    assert os.path.exists(latest_path)
    print(f"[H23B] Saved: {num_path}, {latest_path}")
    print("[H23B] save: OK")


def test_load_latest():
    mgr = CheckpointManager()
    state = mgr.load_latest()
    assert state is not None
    assert state.goal == "test"
    print("[H23B] load_latest: OK")


def test_list():
    mgr = CheckpointManager()
    files = mgr.list()
    assert len(files) > 0
    assert all(f.endswith(".json") for f in files)
    print(f"[H23B] list: {len(files)} checkpoints")
    print("[H23B] list: OK")


def test_info():
    mgr = CheckpointManager()
    info = mgr.info()
    assert len(info) > 0
    assert "name" in info[0]
    assert "size" in info[0]
    print("[H23B] info: OK")


def test_delete_old():
    mgr = CheckpointManager()
    before = len(mgr.list())
    mgr.delete_old(keep=100)  # keep all
    after = len(mgr.list())
    # Should not delete if under limit
    assert after == before
    print("[H23B] delete_old (noop): OK")


def test_sequential_numbering():
    mgr = CheckpointManager()
    num_path, _ = mgr.save(DummyRuntime())
    fname = os.path.basename(num_path)
    assert "checkpoint_" in fname
    assert fname.endswith(".json")
    print(f"[H23B] Sequential: {fname}")
    print("[H23B] numbering: OK")


if __name__ == "__main__":
    print("=" * 60)
    print("H23B — Checkpoint Manager Tests")
    print("=" * 60)
    test_save_checkpoint()
    test_load_latest()
    test_list()
    test_info()
    test_delete_old()
    test_sequential_numbering()
    print("\nAll H23B Tests Passed!")

