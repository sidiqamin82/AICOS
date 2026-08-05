"""
H21A — Plugin & Extension SDK

Tests:
  - Plugin manifest loading
  - PluginLoader scanning plugins/
  - Dynamic agent registration
  - Tool plugin detection
  - Event plugin subscription
"""

import sys
import os
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import bootstrap

from pathlib import Path
from core.plugin.manifest import PluginManifest, ManifestLoader
from core.plugin.loader import PluginLoader
from core.agent.registry import AgentRegistry
from core.agent.orchestrator import Orchestrator
from core.tools.manager import ToolManager
from core.events.bus import EventBus


# ── Mock Runtime for testing ──

class MockRuntime:
    def __init__(self):
        self.agents = AgentRegistry()
        self.orchestrator = Orchestrator(self.agents)
        self.tools = ToolManager()
        self.bus = EventBus()
        self.kernel = None


# ── H21A: Manifest Loading Tests ──

def test_manifest_loading():
    """Verify plugin.json is correctly parsed."""
    manifest_path = Path("plugins/Research/plugin.json")
    assert manifest_path.exists(), "Research plugin.json should exist"

    manifest = ManifestLoader.load(manifest_path)
    assert manifest.name == "Research"
    assert manifest.type == "agent"
    assert manifest.entry == "agent.py"
    assert manifest.class_name == "ResearchAgent"
    print(f"  [OK] Manifest: {manifest.name} ({manifest.type})")

    manifest_path = Path("plugins/weather/plugin.json")
    manifest = ManifestLoader.load(manifest_path)
    assert manifest.name == "Weather"
    assert manifest.type == "tool"
    print(f"  [OK] Manifest: {manifest.name} ({manifest.type})")

    manifest_path = Path("plugins/logger/plugin.json")
    manifest = ManifestLoader.load(manifest_path)
    assert manifest.name == "Logger"
    assert manifest.type == "event"
    print(f"  [OK] Manifest: {manifest.name} ({manifest.type})")

    print("[H21A] Manifest loading: OK")


def test_manifest_find_in_directory():
    """Verify find_in_directory discovers all plugins."""
    found = ManifestLoader.find_in_directory("plugins")
    names = [m.name for _, m in found]
    print(f"  Found plugins: {names}")

    assert "Research" in names
    assert "Creative" in names
    assert "QA" in names
    assert "Weather" in names
    assert "Logger" in names

    print("[H21A] Find in directory: OK")


# ── H21B: Plugin Loader Tests ──

def test_plugin_loader_agent():
    """Verify PluginLoader loads agent plugins and registers them."""
    runtime = MockRuntime()
    loader = PluginLoader(runtime)
    loader.load_plugins("plugins/")

    # Check agents are registered
    assert runtime.agents.get("Research") is not None, \
        "Research agent should be registered"
    assert runtime.agents.get("Creative") is not None, \
        "Creative agent should be registered"
    assert runtime.agents.get("QA") is not None, \
        "QA agent should be registered"

    registered = runtime.agents.list()
    print(f"  Registered agents: {registered}")
    assert "Research" in registered
    assert "Creative" in registered
    assert "QA" in registered

    print("[H21B] Plugin loader (agents): OK")


def test_plugin_loader_tool():
    """Verify tool plugins are registered in ToolManager."""
    runtime = MockRuntime()
    loader = PluginLoader(runtime)
    loader.load_plugins("plugins/")

    tools = runtime.tools.list()
    tool_names = [t.name.lower() for t in tools]
    print(f"  Registered tools: {tool_names}")

    assert any("weather" in t for t in tool_names), \
        "Weather tool should be registered"

    # Try executing the weather tool
    result = runtime.tools.execute("weather", city="Jakarta")
    assert result is not None
    data = result.data if hasattr(result, 'data') else result
    print(f"  Weather tool result: {data}")

    print("[H21B] Plugin loader (tools): OK")


def test_plugin_loader_event():
    """Verify event plugins are loaded and subscribed."""
    runtime = MockRuntime()
    loader = PluginLoader(runtime)
    loader.load_plugins("plugins/")

    # Emit events and verify logger catches them
    runtime.bus.emit("task_started", task_id=1, description="Test")
    runtime.bus.emit("task_completed", task_id=1, status="completed")
    runtime.bus.emit("task_failed", task_id=2, error="Boom")

    # Logger plugin should have logged these
    assert "Logger" in loader.plugins, \
        "Logger plugin should be loaded"

    logger_manifest, logger_module, logger_instance = loader.plugins["Logger"]
    print(f"  Logger instance: {logger_instance}")
    print(f"  Logger log count: {len(getattr(logger_instance, 'log', []))}")

    print("[H21B] Plugin loader (events): OK")


# ── H21C: Dynamic Registration ──

def test_dynamic_registration():
    """Verify agents are accessible via orchestrator after plugin loading."""
    runtime = MockRuntime()
    loader = PluginLoader(runtime)
    loader.load_plugins("plugins/")

    # Access via orchestrator (as runtime code would)
    research = runtime.orchestrator.registry.get("Research")
    assert research is not None, \
        "Research should be accessible via orchestrator"

    creative = runtime.orchestrator.registry.get("Creative")
    assert creative is not None, \
        "Creative should be accessible via orchestrator"

    print(f"  Orchestrator agents: {runtime.orchestrator.registry.list()}")
    print("[H21C] Dynamic registration: OK")


# ── H21D: SDK Import ──

def test_sdk_import():
    """Verify public SDK imports from aicos work."""
    try:
        from aicos import Agent, Tool, subscribe, PluginLoader, Runtime

        # Verify they are the correct classes
        assert Agent is not None, "Agent class should be importable"
        assert Tool is not None, "Tool class should be importable"
        assert callable(subscribe), "subscribe should be a callable decorator"
        assert PluginLoader is not None, "PluginLoader should be importable"
        assert Runtime is not None, "Runtime should be importable"

        print(f"  [OK] Agent={Agent.__name__}")
        print(f"  [OK] Tool={Tool.__name__}")
        print(f"  [OK] PluginLoader imported")
        print(f"  [OK] Runtime imported")
        print("[H21D] SDK import: OK")

    except ImportError as e:
        print(f"  [FAIL] Import error: {e}")
        raise


# ── Main ──

if __name__ == "__main__":
    print("=" * 60)
    print("H21 — Plugin & Extension SDK")
    print("=" * 60)

    print("\n>>> Test 1: Manifest Loading")
    test_manifest_loading()

    print("\n>>> Test 2: Find Plugins in Directory")
    test_manifest_find_in_directory()

    print("\n>>> Test 3: Plugin Loader (Agents)")
    test_plugin_loader_agent()

    print("\n>>> Test 4: Plugin Loader (Tools)")
    test_plugin_loader_tool()

    print("\n>>> Test 5: Plugin Loader (Events)")
    test_plugin_loader_event()

    print("\n>>> Test 6: Dynamic Registration")
    test_dynamic_registration()

    print("\n>>> Test 7: SDK Import")
    test_sdk_import()

    print("\n" + "=" * 60)
    print("All H21 Tests Passed!")
    print("Plugin & Extension SDK OK")
    print("=" * 60)
