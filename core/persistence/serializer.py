"""
H23A — Runtime Serializer (Production)

Serializes Runtime state (RuntimeState) to/from JSON.
Persists: goal, tasks, metrics, tracer, memory, events, plugins, agents,
          checkpoint_id, runtime metadata, checksum, config, workflow DAG.
"""

import hashlib
import json
import os
from datetime import datetime


def _compute_checksum(data: dict) -> str:
    """Compute SHA-256 checksum of a dict's JSON representation."""
    raw = json.dumps(data, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()[:16]


def _make_checkpoint_id() -> str:
    """Generate a unique checkpoint ID: cp_YYYYMMDD_HHMMSS"""
    return "cp_" + datetime.now().strftime("%Y%m%d_%H%M%S")


class RuntimeState:
    """
    Pure-data representation of a Runtime snapshot.

    Attributes:
        schema_version: Integer schema version for future migrations.
        runtime_version: Version string of AICOS.
        checkpoint_id: Unique checkpoint identifier (cp_<timestamp>).
        created_at: ISO timestamp when snapshot was taken.
        checksum: SHA-256 hex digest of state (for corruption detection).
        goal: The original execution goal string.
        tasks: List of Task dicts (from Task.to_dict()).
        metrics: Dict from MetricsCollector.summary().
        tracer: Dict from WorkflowTracer.report().
        memory: Dict with conversation history and summary.
        events: List of event dicts from event log.
        plugins: List of plugin name strings.
        agents: List of agent name strings.
        config: Runtime configuration dict (parallel, max_workers, etc.).
        workflow: Explicit DAG representation (nodes, edges).
        runtime: Runtime metadata (status, current_task, counts).
    """

    SCHEMA_VERSION = 1
    RUNTIME_VERSION = "1.1.0"

    def __init__(
        self,
        goal="",
        tasks=None,
        metrics=None,
        tracer=None,
        memory=None,
        events=None,
        plugins=None,
        agents=None,
        config=None,
        workflow=None,
        runtime_meta=None,
    ):
        self.schema_version = self.SCHEMA_VERSION
        self.runtime_version = self.RUNTIME_VERSION
        self.checkpoint_id = _make_checkpoint_id()
        self.created_at = datetime.now().isoformat()
        self.checksum = ""
        self.goal = goal
        self.tasks = tasks or []
        self.metrics = metrics or {}
        self.tracer = tracer or {}
        self.memory = memory or {}
        self.events = events or []
        self.plugins = plugins or []
        self.agents = agents or []
        self.config = config or {}
        self.workflow = workflow or {"nodes": [], "edges": []}
        self.runtime_meta = runtime_meta or {}

    # ── helpers ────────────────────────────────────────────────

    def _build_runtime_meta(self):
        """Derive runtime metadata from tasks list."""
        completed = sum(1 for t in self.tasks if t.get("status") == "completed")
        failed = sum(1 for t in self.tasks if t.get("status") == "failed")
        pending = sum(1 for t in self.tasks if t.get("status") == "pending")
        running = sum(1 for t in self.tasks if t.get("status") == "running")

        # Find current running task (lowest id that is running)
        current_task = None
        for t in sorted(self.tasks, key=lambda x: x.get("id", 0)):
            if t.get("status") == "running":
                current_task = t.get("id")
                break

        status = "completed" if completed == len(self.tasks) and len(self.tasks) > 0 else "running"

        return {
            "status": status,
            "current_task": current_task,
            "completed_tasks": completed,
            "pending_tasks": pending,
            "failed_tasks": failed,
            "running_tasks": running,
            "total_tasks": len(self.tasks),
        }

    def _build_workflow(self):
        """Derive explicit DAG from task dependencies."""
        nodes = []
        edges = []
        for t in self.tasks:
            tid = t.get("id")
            if tid is not None:
                nodes.append(tid)
                for dep in t.get("depends", []):
                    edges.append([dep, tid])
        return {"nodes": nodes, "edges": edges}

    def to_dict(self):
        """Export full state as a JSON-compatible dict."""
        # Derive runtime meta and workflow if not explicitly set
        runtime_meta = self._build_runtime_meta() if not self.runtime_meta else self.runtime_meta
        workflow = self._build_workflow()

        payload = {
            "schema_version": self.schema_version,
            "runtime_version": self.runtime_version,
            "checkpoint_id": self.checkpoint_id,
            "created_at": self.created_at,
            "checksum": "",  # placeholder, computed below
            "config": self.config,
            "runtime": runtime_meta,
            "workflow": workflow,
            "state": {
                "goal": self.goal,
                "tasks": self.tasks,
                "metrics": self.metrics,
                "tracer": self.tracer,
                "memory": self.memory,
                "events": self.events,
                "plugins": self.plugins,
                "agents": self.agents,
            },
        }

        # Compute checksum over state only
        payload["checksum"] = _compute_checksum(payload["state"])
        return payload

    @classmethod
    def from_dict(cls, data):
        """Reconstruct RuntimeState from a dict (loaded from JSON)."""
        state_data = data.get("state", {})
        instance = cls(
            goal=state_data.get("goal", ""),
            tasks=state_data.get("tasks", []),
            metrics=state_data.get("metrics", {}),
            tracer=state_data.get("tracer", {}),
            memory=state_data.get("memory", {}),
            events=state_data.get("events", []),
            plugins=state_data.get("plugins", []),
            agents=state_data.get("agents", []),
            config=data.get("config", {}),
            workflow=data.get("workflow", {"nodes": [], "edges": []}),
            runtime_meta=data.get("runtime", {}),
        )
        # Preserve metadata
        instance.schema_version = data.get("schema_version", cls.SCHEMA_VERSION)
        instance.runtime_version = data.get("runtime_version", cls.RUNTIME_VERSION)
        instance.checkpoint_id = data.get("checkpoint_id", instance.checkpoint_id)
        instance.created_at = data.get("created_at", instance.created_at)
        instance.checksum = data.get("checksum", "")
        return instance

    def verify_checksum(self) -> bool:
        """
        Verify that the stored checksum matches the current state.

        Returns:
            True if checksum is valid or empty, False if corrupted.
        """
        if not self.checksum:
            return True  # no checksum to verify
        state_dict = {
            "goal": self.goal,
            "tasks": self.tasks,
            "metrics": self.metrics,
            "tracer": self.tracer,
            "memory": self.memory,
            "events": self.events,
            "plugins": self.plugins,
            "agents": self.agents,
        }
        expected = _compute_checksum(state_dict)
        return self.checksum == expected


class RuntimeSerializer:
    """
    Handles serialization/deserialization of RuntimeState.

    Usage:
        state = RuntimeSerializer.to_state(runtime)
        RuntimeSerializer.save(state, "checkpoint.json")
        loaded = RuntimeSerializer.load("checkpoint.json")
    """

    @staticmethod
    def to_state(runtime):
        """
        Extract serializable state from a Runtime object.

        Args:
            runtime: A Runtime instance with .planner, .bus, .memory,
                     .agents, .plugin_loader, .kernel attributes.

        Returns:
            RuntimeState populated with runtime data.
        """
        # Goal
        goal = ""
        if hasattr(runtime, 'goal'):
            goal = runtime.goal

        # Tasks
        tasks = []
        if hasattr(runtime, 'planner') and runtime.planner is not None:
            planner = runtime.planner
            if hasattr(planner, 'planner') and planner.planner is not None:
                for t in planner.planner.pending():
                    tasks.append(t.to_dict())
            if hasattr(planner, '_finished') and planner._finished:
                for t in planner._finished:
                    tasks.append(t.to_dict())

        # Metrics
        metrics = {}
        if hasattr(runtime, 'bus') and runtime.bus is not None:
            bus = runtime.bus
            if hasattr(bus, '_metrics') and bus._metrics is not None:
                metrics = bus._metrics.summary()

        # Tracer
        tracer = {}
        if hasattr(runtime, 'planner') and runtime.planner is not None:
            planner = runtime.planner
            if hasattr(planner, 'parallel') and planner.parallel is not None:
                if hasattr(planner.parallel, 'tracer') and planner.parallel.tracer is not None:
                    tracer = planner.parallel.tracer.report()

        # Memory
        memory = {}
        if hasattr(runtime, 'memory') and runtime.memory is not None:
            mem = runtime.memory
            memory = {
                "history": mem.persistent_history() if hasattr(mem, 'persistent_history') else [],
                "summary": mem.get_summary() if hasattr(mem, 'get_summary') else "",
                "size": mem.size() if hasattr(mem, 'size') else 0,
            }

        # Events
        events = []
        if hasattr(runtime, 'bus') and runtime.bus is not None:
            bus = runtime.bus
            if hasattr(bus, '_event_log'):
                events = bus._event_log
            elif hasattr(bus, '_dashboard') and bus._dashboard is not None:
                events = bus._dashboard._event_log

        # Plugins
        plugins = []
        if hasattr(runtime, 'plugin_loader') and runtime.plugin_loader is not None:
            try:
                plugins = list(runtime.plugin_loader.plugins.keys())
            except Exception:
                plugins = list(runtime.plugin_loader.plugins) if hasattr(runtime.plugin_loader, 'plugins') else []
        elif hasattr(runtime, 'kernel') and runtime.kernel is not None:
            if hasattr(runtime.kernel, 'list'):
                plugins = runtime.kernel.list()
            elif hasattr(runtime.kernel, '_agents'):
                plugins = list(runtime.kernel._agents.keys())

        # Agents
        agents = []
        if hasattr(runtime, 'agents') and runtime.agents is not None:
            if hasattr(runtime.agents, 'list'):
                agents = runtime.agents.list()

        # Config
        config = {}
        if hasattr(runtime, 'config') and runtime.config is not None:
            try:
                raw = runtime.config
                if isinstance(raw, dict):
                    config = raw
                elif hasattr(raw, 'get'):
                    config = {
                        k: raw.get(k)
                        for k in ('parallel', 'max_workers', 'autosave', 'model', 'provider')
                        if raw.get(k) is not None
                    }
            except Exception:
                pass

        return RuntimeState(
            goal=goal,
            tasks=tasks,
            metrics=metrics,
            tracer=tracer,
            memory=memory,
            events=events,
            plugins=plugins,
            agents=agents,
            config=config,
        )

    @staticmethod
    def save(runtime, path):
        """
        Serialize a Runtime to JSON file.

        Args:
            runtime: Runtime instance.
            path: File path to write JSON checkpoint.

        Returns:
            The path written to.
        """
        state = RuntimeSerializer.to_state(runtime)
        data = state.to_dict()
        os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return path

    @staticmethod
    def load(path):
        """
        Load RuntimeState from a JSON checkpoint file.

        Args:
            path: Path to checkpoint JSON file.

        Returns:
            RuntimeState instance.

        Raises:
            ValueError: If checksum verification fails.
        """
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        state = RuntimeState.from_dict(data)
        if not state.verify_checksum():
            raise ValueError(
                f"Checkpoint {path} is corrupted: checksum mismatch "
                f"(expected {state.checksum})"
            )
        return state
