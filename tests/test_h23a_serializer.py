"""
H23A — Runtime Serializer Tests
"""

import sys, os, json, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import bootstrap

from core.persistence.serializer import RuntimeState, RuntimeSerializer, _make_checkpoint_id


class DummyTask:
    def __init__(self, id=1, description="test", agent="Research", status="completed"):
        self.id = id
        self.description = description
        self.agent = agent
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
        return {
            "id": self.id, "description": self.description, "agent": self.agent,
            "tool": self.tool, "args": self.args, "depends": self.depends,
            "status": self.status, "result": self.result, "error": self.error,
            "retry": self.retry, "max_retry": self.max_retry, "review": self.review,
        }


class DummyPlanner:
    class Inner:
        def pending(self):
            return [DummyTask(1, "Research AI", "Research"),
                    DummyTask(2, "Write article", "Creative")]
    def __init__(self):
        self.planner = self.Inner()
        self._finished = []


class DummyBus:
    class M:
        def summary(self):
            return {"started": 2, "completed": 1, "failed": 0, "retried": 0, "duration": 1.5}
    def __init__(self):
        self._metrics = self.M()
        self._event_log = [
            {"time": "10:00:00", "event": "task_started", "agent": "Research"},
            {"time": "10:00:05", "event": "task_completed", "agent": "Research"},
        ]


class DummyParallel:
    class T:
        def report(self):
            return {1: {"duration": 1.2, "status": "completed", "retry": 0}}
    def __init__(self):
        self.tracer = self.T()


class DummyMemory:
    def persistent_history(self):
        return [{"role": "user", "content": "hello"}]
    def get_summary(self):
        return "Test summary"
    def size(self):
        return 1


class DummyPluginLoader:
    def __init__(self):
        self.plugins = {"Research": {}, "Creative": {}}


class DummyAgents:
    def list(self):
        return ["Research", "Creative", "QA"]


class DummyKernel:
    def list(self):
        return ["Research", "Creative"]


class DummyRuntime:
    def __init__(self):
        self.goal = "Buat artikel AI"
        self.planner = DummyPlanner()
        self.bus = DummyBus()
        self.memory = DummyMemory()
        self.plugin_loader = DummyPluginLoader()
        self.agents = DummyAgents()
        self.kernel = DummyKernel()


# -------------------------------------------------

def test_to_state():
    runtime = DummyRuntime()
    state = RuntimeSerializer.to_state(runtime)
    assert state is not None
    assert state.goal == "Buat artikel AI"
    assert len(state.tasks) > 0
    data = state.to_dict()
    assert "state" in data
    assert "goal" in data["state"]
    assert "metrics" in data["state"]
    assert "tracer" in data["state"]
    assert "memory" in data["state"]
    assert "events" in data["state"]
    assert "plugins" in data["state"]
    assert "agents" in data["state"]
    print("[H23A] to_state: OK")


def test_to_state_metadata():
    runtime = DummyRuntime()
    state = RuntimeSerializer.to_state(runtime)
    data = state.to_dict()
    assert data["schema_version"] == RuntimeState.SCHEMA_VERSION
    assert data["runtime_version"] == RuntimeState.RUNTIME_VERSION
    assert "created_at" in data
    assert "checkpoint_id" in data
    assert data["checkpoint_id"].startswith("cp_")
    print("[H23A] Metadata: OK")


def test_save_load():
    runtime = DummyRuntime()
    with tempfile.NamedTemporaryFile(suffix=".json", delete=False, mode='w') as f:
        path = f.name
    try:
        RuntimeSerializer.save(runtime, path)
        assert os.path.exists(path)
        with open(path, 'r') as f:
            data = json.load(f)
        assert "schema_version" in data
        assert "state" in data
        assert data["state"]["goal"] == "Buat artikel AI"

        loaded = RuntimeSerializer.load(path)
        assert loaded.goal == "Buat artikel AI"
        assert loaded.schema_version == RuntimeState.SCHEMA_VERSION
        print("[H23A] save/load: OK")
    finally:
        os.unlink(path)


def test_from_dict():
    data = {
        "schema_version": 1,
        "runtime_version": "1.1.0",
        "checkpoint_id": "cp_20260724_test",
        "created_at": "2026-07-24T16:00:00",
        "config": {"parallel": True, "max_workers": 4},
        "runtime": {"status": "running", "current_task": 2, "completed_tasks": 1},
        "workflow": {"nodes": [1, 2], "edges": [[1, 2]]},
        "state": {
            "goal": "Test goal",
            "tasks": [{"id": 1, "status": "completed", "depends": []}],
            "metrics": {"started": 1},
            "tracer": {},
            "memory": {},
            "events": [],
            "plugins": ["Research"],
            "agents": ["Research"],
        },
    }
    # Add checksum
    from core.persistence.serializer import _compute_checksum
    data["checksum"] = _compute_checksum(data["state"])

    state = RuntimeState.from_dict(data)
    assert state.goal == "Test goal"
    assert len(state.tasks) == 1
    assert state.plugins == ["Research"]
    assert state.agents == ["Research"]
    assert state.config == {"parallel": True, "max_workers": 4}
    assert state.workflow == {"nodes": [1, 2], "edges": [[1, 2]]}
    assert state.runtime_meta["status"] == "running"
    assert state.checkpoint_id == "cp_20260724_test"
    print("[H23A] from_dict: OK")


def test_checksum():
    state = RuntimeState(goal="test")
    data = state.to_dict()
    assert "checksum" in data
    assert len(data["checksum"]) > 0
    assert state.verify_checksum() is True
    print("[H23A] checksum valid: OK")


def test_checksum_corruption():
    state = RuntimeState(goal="test")
    data = state.to_dict()
    # Corrupt state
    data["state"]["goal"] = "corrupted"
    corrupted = RuntimeState.from_dict(data)
    assert corrupted.verify_checksum() is False
    print("[H23A] checksum corrupted detected: OK")


def test_checkpoint_id():
    cid = _make_checkpoint_id()
    assert cid.startswith("cp_")
    assert len(cid) > 5
    print(f"[H23A] checkpoint_id: {cid}")
    print("[H23A] checkpoint_id: OK")


def test_runtime_meta_auto():
    """Runtime metadata is auto-derived from tasks."""
    state = RuntimeState(
        goal="test",
        tasks=[
            {"id": 1, "status": "completed"},
            {"id": 2, "status": "pending"},
            {"id": 3, "status": "failed"},
        ]
    )
    data = state.to_dict()
    meta = data["runtime"]
    assert meta["completed_tasks"] == 1
    assert meta["pending_tasks"] == 1
    assert meta["failed_tasks"] == 1
    assert meta["total_tasks"] == 3
    assert meta["status"] == "running"
    print("[H23A] runtime_meta auto: OK")


def test_workflow_auto():
    """Workflow DAG is auto-derived from task dependencies."""
    state = RuntimeState(
        goal="test",
        tasks=[
            {"id": 1, "status": "completed", "depends": []},
            {"id": 2, "status": "pending", "depends": [1]},
            {"id": 3, "status": "pending", "depends": [1]},
        ]
    )
    data = state.to_dict()
    wf = data["workflow"]
    assert set(wf["nodes"]) == {1, 2, 3}
    assert [1, 2] in wf["edges"]
    assert [1, 3] in wf["edges"]
    print("[H23A] workflow auto: OK")


def test_config_preserved():
    """Runtime config is preserved in checkpoint."""
    state = RuntimeState(
        goal="test",
        config={"parallel": True, "max_workers": 4, "autosave": True}
    )
    data = state.to_dict()
    assert data["config"]["parallel"] is True
    assert data["config"]["max_workers"] == 4
    assert data["config"]["autosave"] is True
    print("[H23A] config preserved: OK")


def test_versioning():
    state = RuntimeState(goal="test")
    assert state.schema_version == 1
    assert state.runtime_version == "1.1.0"
    print("[H23A] versioning: OK")


if __name__ == "__main__":
    print("=" * 60)
    print("H23A — Runtime Serializer Tests")
    print("=" * 60)
    test_to_state()
    test_to_state_metadata()
    test_save_load()
    test_from_dict()
    test_checksum()
    test_checksum_corruption()
    test_checkpoint_id()
    test_runtime_meta_auto()
    test_workflow_auto()
    test_config_preserved()
    test_versioning()
    print("\nAll H23A Tests Passed!")

