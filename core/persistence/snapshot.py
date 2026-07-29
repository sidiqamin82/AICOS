"""
H23D — Auto Snapshot

Automatically saves checkpoints at intervals or after each task completion.
"""

import threading
import time

from core.persistence.checkpoint import CheckpointManager


class AutoSnapshot:
    """
    Automatically saves runtime checkpoints.

    Two modes (can combine):
        1. Interval-based: saves every N seconds.
        2. Task-based: saves after each task completes.

    Usage:
        snap = AutoSnapshot(runtime, interval=30)
        snap.start()

        # Or after task:
        snap.on_task_complete()

        snap.stop()
    """

    def __init__(self, runtime, interval=0, on_task=False, keep=5):
        """
        Args:
            runtime: Runtime instance to snapshot.
            interval: Seconds between automatic snapshots (0 = disabled).
            on_task: If True, snapshot after each task completion event.
            keep: Number of checkpoints to retain.
        """
        self.runtime = runtime
        self.interval = interval
        self.on_task = on_task
        self.keep = keep
        self._manager = CheckpointManager()
        self._timer = None
        self._running = False

    def start(self):
        """Start the auto-snapshot timer (if interval > 0)."""
        if self.interval <= 0:
            return
        self._running = True
        self._schedule()

    def stop(self):
        """Stop the auto-snapshot timer."""
        self._running = False
        if self._timer is not None:
            self._timer.cancel()
            self._timer = None

    def _schedule(self):
        """Schedule the next snapshot."""
        if not self._running:
            return
        self._timer = threading.Timer(self.interval, self._snapshot_and_reschedule)
        self._timer.daemon = True
        self._timer.start()

    def _snapshot_and_reschedule(self):
        """Take a snapshot and schedule the next one."""
        if not self._running:
            return
        self.snapshot()
        self._schedule()

    def snapshot(self):
        """Take an immediate snapshot (task-based or manual)."""
        self._manager.save(self.runtime)
        self._manager.delete_old(keep=self.keep)

    def on_task_complete(self):
        """Called when a task completes (for task-based snapshots)."""
        if self.on_task:
            self.snapshot()

    def status(self):
        """Return current auto-snapshot configuration."""
        return {
            "running": self._running,
            "interval": self.interval,
            "on_task": self.on_task,
            "keep": self.keep,
        }

