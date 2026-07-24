"""
H21A — Plugin Manifest

Format manifest plugin sederhana:

{
    "name": "Research",
    "version": "1.0.0",
    "author": "Sidiq",
    "entry": "agent.py",
    "class": "ResearchAgent",
    "type": "agent"
}

type: "agent" | "tool" | "event"
"""

import json
from pathlib import Path
from dataclasses import dataclass, field


@dataclass
class PluginManifest:
    name: str
    version: str = "1.0.0"
    author: str = ""
    entry: str = "plugin.py"
    class_name: str = ""
    type: str = "agent"  # agent | tool | event
    dependencies: list = field(default_factory=list)


class ManifestLoader:
    """Loads and validates plugin.json manifest files."""

    @staticmethod
    def load(manifest_path: str | Path) -> PluginManifest:
        path = Path(manifest_path)
        if not path.exists():
            raise FileNotFoundError(f"Manifest not found: {path}")

        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Validate required fields
        if "name" not in data:
            raise ValueError(f"Missing 'name' in manifest: {path}")

        if "type" not in data:
            raise ValueError(f"Missing 'type' in manifest: {path}")

        if data["type"] not in ("agent", "tool", "event"):
            raise ValueError(
                f"Invalid type '{data['type']}' in manifest: {path}. "
                f"Must be 'agent', 'tool', or 'event'."
            )

        # Resolve class_name if not explicitly set
        class_name = data.get("class", "")
        if not class_name:
            # Derive from entry filename: agent.py -> Agent (capitalized)
            entry_stem = Path(data.get("entry", "plugin.py")).stem
            class_name = entry_stem.capitalize() + "Plugin"

        return PluginManifest(
            name=data["name"],
            version=data.get("version", "1.0.0"),
            author=data.get("author", ""),
            entry=data.get("entry", "plugin.py"),
            class_name=data.get("class", class_name),
            type=data["type"],
            dependencies=data.get("dependencies", [])
        )

    @staticmethod
    def find_in_directory(plugins_dir: str | Path) -> list[tuple[Path, PluginManifest]]:
        """Scan a directory for all plugin.json files and return (dir_path, manifest) pairs."""
        plugins_dir = Path(plugins_dir)
        if not plugins_dir.exists():
            return []

        results = []
        for subdir in sorted(plugins_dir.iterdir()):
            if not subdir.is_dir():
                continue
            manifest_path = subdir / "plugin.json"
            if manifest_path.exists():
                try:
                    manifest = ManifestLoader.load(manifest_path)
                    results.append((subdir, manifest))
                except (json.JSONDecodeError, ValueError, FileNotFoundError) as e:
                    print(f"[WARN] Failed to load plugin from {subdir}: {e}")
        return results
