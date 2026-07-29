"""
H23F — State Versioning Tests

Ensures checkpoint format includes schema version for future migrations.
"""

import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import bootstrap

from core.persistence.serializer import RuntimeState


def test_default_schema_version():
    state = RuntimeState()
    assert state.schema_version == 1
    print("[H23F] Default schema v1: OK")


def test_runtime_version():
    state = RuntimeState()
    assert state.runtime_version == "1.1.0"
    print("[H23F] Runtime version: OK")


def test_timestamp():
    state = RuntimeState()
    assert "T" in state.created_at
    assert len(state.created_at) > 10
    print("[H23F] Timestamp: OK")


def test_export_includes_version():
    state = RuntimeState(goal="test")
    data = state.to_dict()
    assert "schema_version" in data
    assert "runtime_version" in data
    assert data["schema_version"] == 1
    assert data["runtime_version"] == "1.1.0"
    print("[H23F] Export includes version: OK")


def test_from_dict_preserves_version():
    data = {
        "schema_version": 1,
        "runtime_version": "1.1.0",
        "checkpoint_id": "cp_20260724_test",
        "created_at": "2026-07-24T16:00:00",
        "config": {},
        "runtime": {},
        "workflow": {"nodes": [], "edges": []},
        "state": {"goal": "test"},
    }
    state = RuntimeState.from_dict(data)
    assert state.schema_version == 1
    assert state.runtime_version == "1.1.0"
    assert state.created_at == "2026-07-24T16:00:00"
    print("[H23F] Preserve version on load: OK")


def test_empty_state_consistent():
    state = RuntimeState()
    data = state.to_dict()
    assert data["state"]["goal"] == ""
    assert data["state"]["tasks"] == []
    assert data["state"]["metrics"] == {}
    assert data["state"]["tracer"] == {}
    assert data["state"]["memory"] == {}
    assert data["state"]["events"] == []
    assert data["state"]["plugins"] == []
    assert data["state"]["agents"] == []
    # New fields present
    assert "checkpoint_id" in data
    assert "checksum" in data
    assert "config" in data
    assert "runtime" in data
    assert "workflow" in data
    print("[H23F] Empty state consistent: OK")


def test_serialize_deserialize_cycle():
    original = RuntimeState(
        goal="Test goal",
        tasks=[{"id": 1, "status": "completed", "depends": []}],
        metrics={"started": 1},
        plugins=["Research"],
        agents=["Research"],
    )
    data = original.to_dict()
    json_str = json.dumps(data)
    loaded_dict = json.loads(json_str)
    loaded = RuntimeState.from_dict(loaded_dict)

    assert loaded.schema_version == original.schema_version
    assert loaded.runtime_version == original.runtime_version
    assert loaded.goal == original.goal
    assert loaded.tasks == original.tasks
    assert loaded.metrics == original.metrics
    assert loaded.plugins == original.plugins
    assert loaded.agents == original.agents
    # checkpoint_id is regenerated on from_dict via constructor,
    # but overridden from data after construction
    assert loaded.checkpoint_id == original.checkpoint_id
    print("[H23F] Round-trip: OK")


def test_checkpoint_id_in_export():
    state = RuntimeState(goal="test")
    data = state.to_dict()
    assert data["checkpoint_id"].startswith("cp_")
    print("[H23F] checkpoint_id in export: OK")


def test_checksum_in_export():
    state = RuntimeState(goal="test")
    data = state.to_dict()
    assert len(data["checksum"]) == 16  # SHA-256 truncated
    assert data["checksum"] != ""
    print("[H23F] checksum in export: OK")


if __name__ == "__main__":
    print("=" * 60)
    print("H23F — State Versioning Tests")
    print("=" * 60)
    test_default_schema_version()
    test_runtime_version()
    test_timestamp()
    test_export_includes_version()
    test_from_dict_preserves_version()
    test_empty_state_consistent()
    test_serialize_deserialize_cycle()
    test_checkpoint_id_in_export()
    test_checksum_in_export()
    print("\nAll H23F Tests Passed!")
