"""
H23C — Resume Engine (Recovery)

Analyzes checkpoint state and determines which tasks to skip, retry, or execute.
"""

from core.persistence.checkpoint import CheckpointManager


class ResumeEngine:
    """
    Determines what to do with each task after a restart.

    Rules:
        - "completed" → skip
        - "failed"    → retry (up to max_retry)
        - "running"   → retry (assume crash)
        - "pending"   → execute normally

    Usage:
        engine = ResumeEngine()
        plan = engine.build_plan(state)
        # plan = [("skip", task), ("retry", task), ("execute", task), ...]
    """

    def build_plan(self, state):
        """
        Analyze RuntimeState and build an execution plan.

        Args:
            state: RuntimeState with .tasks list.

        Returns:
            List of (action: str, task: dict) tuples.
            action is one of: "skip", "retry", "execute"
        """
        plan = []
        for task_dict in state.tasks:
            status = task_dict.get("status", "pending")
            if status == "completed":
                plan.append(("skip", task_dict))
            elif status == "failed":
                plan.append(("retry", task_dict))
            elif status == "running":
                plan.append(("retry", task_dict))
            else:  # pending
                plan.append(("execute", task_dict))
        return plan

    def resume(self, state):
        """
        Get the list of tasks that still need work.

        Args:
            state: RuntimeState.

        Returns:
            List of task dicts that need retry or execution.
        """
        plan = self.build_plan(state)
        return [
            task for action, task in plan
            if action in ("retry", "execute")
        ]

    @staticmethod
    def recover():
        """
        Quick recovery: load latest checkpoint and return resume-ready tasks.

        Returns:
            Tuple of (RuntimeState, list_of_resume_tasks) or (None, []) if no checkpoint.
        """
        mgr = CheckpointManager()
        state = mgr.load_latest()
        if state is None:
            return None, []
        engine = ResumeEngine()
        tasks = engine.resume(state)
        return state, tasks

