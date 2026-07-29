"""
H20F — Goal Completion Loop

Wraps the AutonomousExecutor in a goal-achievement loop:

    while goal not achieved:
        result = executor.run(goal)
        if goal_completed(result):
            break
        goal = next_goal(result, goal)  # generate corrective tasks

The Supervisor now supervises GOAL achievement, not just task execution.
"""

from core.executor.autonomous import AutonomousExecutor
from core.decomposition.decomposer import SubTask, GoalDecomposer


class GoalCompletionLoop:
    """
    High-level goal completion loop that repeatedly executes the autonomous
    team pipeline until the goal is confirmed achieved.

    Usage:
        runtime = Runtime()
        loop = GoalCompletionLoop(runtime)
        result = loop.run_loop("Buat artikel AI Agent dengan thumbnail.")
    """

    def __init__(self, runtime, executor=None, max_loops=5):
        self.runtime = runtime
        self.executor = executor or AutonomousExecutor(runtime)
        self.max_loops = max_loops
        self.loop_count = 0
        self.history = []

    def run_loop(self, goal: str):
        """
        Run the goal completion loop.

        Args:
            goal: Natural language goal description.

        Returns:
            Dict with:
                - goal: original goal
                - loops: list of per-loop results
                - approved: whether goal was achieved
                - total_loops: number of loops executed
        """
        print("\n" + "=" * 60)
        print(f"[H20F] Goal Completion Loop Started")
        print(f"[H20F] Goal: {goal}")
        print("=" * 60)

        original_goal = goal
        loop_results = []

        while self.loop_count < self.max_loops:
            self.loop_count += 1
            print(f"\n{'-' * 50}")
            print(f"[H20F] Loop #{self.loop_count}")
            print(f"{'-' * 50}")

            # Execute the autonomous team pipeline
            result = self.executor.run(goal)

            # Store loop result
            loop_entry = {
                "loop": self.loop_count,
                "goal": goal,
                "tasks": result,
                "approved": False
            }

            # Check if goal is achieved
            if self._goal_completed(result):
                loop_entry["approved"] = True
                loop_results.append(loop_entry)
                print(f"\n[OK H20F] Goal achieved in loop #{self.loop_count}!")
                return {
                    "goal": original_goal,
                    "loops": loop_results,
                    "approved": True,
                    "total_loops": self.loop_count
                }

            # Goal not achieved — generate new/corrective tasks
            print(f"\n[! H20F] Goal not yet achieved. Generating corrective tasks...")
            loop_results.append(loop_entry)

            new_goal = self._next_goal(result, goal)
            goal = new_goal
            self.history.append({
                "loop": self.loop_count,
                "goal": goal,
                "result": result
            })

        # Max loops reached without approval
        print(f"\n[! H20F] Max loops ({self.max_loops}) reached. Goal not achieved.")
        return {
            "goal": original_goal,
            "loops": loop_results,
            "approved": False,
            "total_loops": self.loop_count
        }

    def _goal_completed(self, tasks) -> bool:
        """
        Determine if the goal is achieved based on task results.

        Checks:
        1. All tasks completed (none failed)
        2. Any task result contains explicit approval marker
        3. If ALL tasks finished with completed status, goal is achieved

        Returns:
            True if goal is achieved, False otherwise.
        """
        if not tasks:
            return False

        # Check for explicit QA approval in task result dicts
        for task in tasks:
            if task.result and isinstance(task.result, dict):
                if task.result.get("approved") is True:
                    return True

        # If ANY task failed, goal is NOT achieved
        any_failed = any(task.status == "failed" for task in tasks)
        if any_failed:
            return False

        # If all tasks completed successfully, goal achieved
        all_completed = all(task.status == "completed" for task in tasks)
        if all_completed and len(tasks) > 0:
            return True

        return False

    def _next_goal(self, tasks, original_goal: str) -> str:
        """
        Generate a new/corrective goal based on failed or incomplete tasks.
        """
        failed_tasks = [t for t in tasks if t.status == "failed"]
        completed_tasks = [t for t in tasks if t.status == "completed"]

        corrections = []

        for task in failed_tasks:
            corrections.append(
                f"Perbaiki task '{task.description}' "
                f"(error: {task.error or 'unknown'})"
            )

        for task in completed_tasks:
            if hasattr(task, 'review') and task.review is not None:
                if hasattr(task.review, 'score') and task.review.score < 0.7:
                    corrections.append(
                        f"Revise task '{task.description}' (score: {task.review.score})"
                    )

        if corrections:
            new_goal = original_goal + ". " + " ".join(corrections)
        else:
            new_goal = (
                f"{original_goal}. "
                f"Pastikan semua task selesai dengan baik dan lakukan QA final."
            )

        return new_goal
