"""
H23B — Checkpoint Manager

Manages checkpoint versioning, listing, and cleanup.
"""

import os
import json
import glob
import re
from datetime import datetime

from core.persistence.serializer import RuntimeSerializer


CHECKPOINT_DIR = "checkpoints"
CHECKPOINT_PREFIX = "checkpoint_"
CHECKPOINT_LATEST = f"{CHECKPOINT_PREFIX}latest.json"
CHECKPOINT_PATTERN = re.compile(rf"^{re.escape(CHECKPOINT_PREFIX)}(\d+)\.json$")


class CheckpointManager:
    """
    Manages checkpoint files with versioning.

    Usage:
        mgr = CheckpointManager()
        mgr.save(runtime)          # saves as checkpoint_001.json + _latest.json
        mgr.load_latest()          # loads RuntimeState from _latest.json
        mgr.list()                 # lists all numbered checkpoints
        mgr.delete_old(keep=3)     # keeps only the 3 most recent
    """

    def __init__(self, directory=CHECKPOINT_DIR):
        self.directory = directory
        os.makedirs(self.directory, exist_ok=True)

    def _next_number(self):
        """Determine the next checkpoint sequence number."""
        existing = self.list()
        if not existing:
            return 1
        last = existing[-1]
        match = CHECKPOINT_PATTERN.match(last)
        if match:
            return int(match.group(1)) + 1
        return len(existing) + 1

    def save(self, runtime):
        """
        Save runtime state as a new numbered checkpoint + update latest.

        Args:
            runtime: Runtime instance to serialize.

        Returns:
            Tuple of (numbered_path, latest_path).
        """
        num = self._next_number()
        numbered_name = f"{CHECKPOINT_PREFIX}{num:03d}.json"
        numbered_path = os.path.join(self.directory, numbered_name)
        latest_path = os.path.join(self.directory, CHECKPOINT_LATEST)

        RuntimeSerializer.save(runtime, numbered_path)
        RuntimeSerializer.save(runtime, latest_path)

        return numbered_path, latest_path

    def load_latest(self):
        """
        Load the most recent checkpoint.

        Returns:
            RuntimeState from the latest checkpoint, or None if no checkpoint exists.
        """
        latest_path = os.path.join(self.directory, CHECKPOINT_LATEST)
        if not os.path.exists(latest_path):
            return None
        return RuntimeSerializer.load(latest_path)

    def load(self, name):
        """
        Load a specific checkpoint by filename.

        Args:
            name: Filename like "checkpoint_003.json".

        Returns:
            RuntimeState or None.
        """
        path = os.path.join(self.directory, name)
        if not os.path.exists(path):
            return None
        return RuntimeSerializer.load(path)

    def list(self):
        """
        List all numbered checkpoint files, sorted.

        Returns:
            List of filenames (e.g. ["checkpoint_001.json", "checkpoint_002.json"]).
        """
        pattern = os.path.join(self.directory, f"{CHECKPOINT_PREFIX}*.json")
        files = []
        for fpath in glob.glob(pattern):
            fname = os.path.basename(fpath)
            if fname == CHECKPOINT_LATEST:
                continue
            if CHECKPOINT_PATTERN.match(fname):
                files.append(fname)
        files.sort()
        return files

    def delete_old(self, keep=5):
        """
        Delete old checkpoints, keeping only the N most recent.

        Args:
            keep: Number of most recent checkpoints to retain.
        """
        files = self.list()
        if len(files) <= keep:
            return
        to_delete = files[:-keep]
        for fname in to_delete:
            path = os.path.join(self.directory, fname)
            try:
                os.remove(path)
            except OSError:
                pass

    def info(self):
        """
        Show summary of all checkpoints.

        Returns:
            List of dicts with name, size, modified time.
        """
        result = []
        for fname in self.list():
            path = os.path.join(self.directory, fname)
            stat = os.stat(path)
            result.append({
                "name": fname,
                "size": stat.st_size,
                "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
            })
        # Also include _latest
        latest_path = os.path.join(self.directory, CHECKPOINT_LATEST)
        if os.path.exists(latest_path):
            stat = os.stat(latest_path)
            result.append({
                "name": CHECKPOINT_LATEST,
                "size": stat.st_size,
                "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
            })
        return result

