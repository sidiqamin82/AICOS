"""
H21B + H21C — Plugin Loader & Dynamic Registration

Scans plugins/ directory, loads manifests, dynamically imports
and registers agents, tools, and event listeners.

Uses spec_from_file_location to avoid module name conflicts.
"""

import sys
import importlib
import importlib.util
import inspect
from pathlib import Path

from core.plugin.manifest import ManifestLoader, PluginManifest
from core.plugin.sdk import Agent as SDKAgent


class PluginLoader:
    """
    Scans a plugins directory and loads all plugins dynamically.

    Usage:
        loader = PluginLoader()
        loader.load_plugins("plugins/")
    """

    def __init__(self, runtime=None):
        self.runtime = runtime
        self.plugins = {}  # name -> (manifest, module, instance)

    def load_plugins(self, plugins_dir: str | Path, runtime=None):
        """Scan and load all plugins from directory."""
        if runtime is not None:
            self.runtime = runtime

        plugins_dir = Path(plugins_dir)
        if not plugins_dir.exists():
            print(f"[PLUGIN] Directory not found: {plugins_dir}")
            return

        found = ManifestLoader.find_in_directory(plugins_dir)
        for plugin_dir, manifest in found:
            self._load_plugin(plugin_dir, manifest)

        print(f"\n[PLUGIN] Total loaded: {len(self.plugins)} plugin(s)")

    def _load_plugin(self, plugin_dir: Path, manifest: PluginManifest):
        """Load a single plugin by its manifest."""
        try:
            # Load the entry module from its exact file path
            entry_path = plugin_dir / manifest.entry
            if not entry_path.exists():
                print(f"[WARN] {manifest.name}: Entry not found: {entry_path}")
                return

            module = self._import_from_path(entry_path)

            # Find the plugin class
            plugin_class = self._find_plugin_class(module, manifest)
            if plugin_class is None:
                print(f"[WARN] {manifest.name}: Class '{manifest.class_name}' not found in {manifest.entry}")
                return

            # Instantiate
            instance = self._instantiate(plugin_class, manifest.type)

            # Register based on type
            if manifest.type == "agent":
                self._register_agent(manifest, instance)
            elif manifest.type == "tool":
                self._register_tool(manifest, instance)
            elif manifest.type == "event":
                self._register_event_plugin(manifest, instance)

            self.plugins[manifest.name] = (manifest, module, instance)
            print(f"[PLUGIN] {manifest.name} ({manifest.type}) loaded")

        except Exception as e:
            import traceback
            traceback.print_exc()
            print(f"[ERROR] Failed to load plugin '{manifest.name}': {e}")

    def _import_from_path(self, file_path: Path):
        """Import a module from an exact file path to avoid cache conflicts."""
        module_name = f"plugin_{file_path.parent.name}_{file_path.stem}"
        spec = importlib.util.spec_from_file_location(module_name, file_path)
        if spec is None:
            raise ImportError(f"Could not load module from {file_path}")
        module = importlib.util.module_from_spec(spec)
        # Store in sys.modules so relative imports work
        sys.modules[module_name] = module
        spec.loader.exec_module(module)
        return module

    def _find_plugin_class(self, module, manifest: PluginManifest):
        """Find the plugin class in the imported module."""
        for _, cls in inspect.getmembers(module, inspect.isclass):
            if cls.__module__ != module.__name__:
                continue
            # Match by explicit class name
            if manifest.class_name and cls.__name__ == manifest.class_name:
                return cls
            # Auto-detect: SDKAgent subclass
            if manifest.type == "agent" and cls is not SDKAgent and issubclass(cls, SDKAgent):
                return cls
        return None

    def _instantiate(self, plugin_class, plugin_type: str):
        """Create an instance of the plugin class."""
        try:
            if plugin_type == "agent" and self.runtime is not None:
                return plugin_class(runtime=self.runtime)
            return plugin_class()
        except TypeError:
            try:
                return plugin_class()
            except TypeError as e:
                raise RuntimeError(f"Cannot instantiate {plugin_class.__name__}: {e}")

    def _register_agent(self, manifest: PluginManifest, instance):
        """Register an agent plugin with the runtime."""
        if self.runtime is None:
            return

        agent_name = getattr(instance, 'name', None) or manifest.name
        if not agent_name:
            agent_name = manifest.name
        instance.name = agent_name

        # Register in agent registry
        if hasattr(self.runtime, 'agents') and self.runtime.agents is not None:
            self.runtime.agents.register(instance)

        # Register in kernel (if available)
        kernel = getattr(self.runtime, 'kernel', None)
        if kernel is not None:
            kernel.register(agent_name, instance)

        # Attach broker if available
        if hasattr(self.runtime, 'broker') and self.runtime.broker is not None:
            instance.broker = self.runtime.broker

    def _register_tool(self, manifest: PluginManifest, instance):
        """Register a tool plugin with the runtime."""
        if self.runtime is None:
            return

        if hasattr(self.runtime, 'tools') and self.runtime.tools is not None:
            tool_name = getattr(instance, 'name', None) or manifest.name
            tool_description = getattr(instance, 'description', "")
            tool_category = "plugin"
            tool_handler = getattr(instance, 'execute', None)
            if tool_handler is None:
                print(f"  [WARN] Tool '{tool_name}' has no execute method")
                return
            self.runtime.tools.register(
                name=tool_name,
                description=tool_description,
                category=tool_category,
                handler=tool_handler,
            )
            print(f"  -> Tool '{tool_name}' registered")

    def _register_event_plugin(self, manifest: PluginManifest, instance):
        """Register an event plugin — subscribes to EventBus."""
        if self.runtime is None:
            return

        bus = getattr(self.runtime, 'bus', None)
        if bus is None and hasattr(self.runtime, 'kernel'):
            kernel = self.runtime.kernel
            if kernel is not None:
                bus = getattr(kernel, 'bus', None)

        if bus is None:
            from core.events.bus import EventBus
            bus = EventBus()
            self.runtime.bus = bus

        for method_name in dir(instance):
            method = getattr(instance, method_name)
            if hasattr(method, '_subscribed_events'):
                for event_name in method._subscribed_events:
                    bus.subscribe(event_name, method)
                    print(f"  -> Subscribed '{event_name}' -> {manifest.name}.{method_name}")
