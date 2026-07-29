"""
H20E — Autonomous Team Execution

Orchestrates the full pipeline:
  decompose → assign → build DAG → execute (scheduler + parallel + reflection + retry)

Hides all internal complexity behind a single entry point: run(goal)
"""

from core.decomposition.ai_decomposer import AIGoalDecomposer
from core.decomposition.decomposer import SubTask
from core.assignment.assigner import AgentAssigner
from core.workflow.dag_builder import DAGBuilder
from core.planner.task import Task
from core.planner.executor import PlannerExecutor


class AutonomousExecutor:
    """
    High-level executor that takes a goal and runs the entire autonomous team pipeline.

    Usage:
        runtime = Runtime()
        executor = AutonomousExecutor(runtime)
        result = executor.run("Buat artikel AI lengkap dengan thumbnail.")
    """

    def __init__(self, runtime):
        self.runtime = runtime

        # Pipeline components
        self.decomposer = AIGoalDecomposer(runtime.ai)
        self.assigner = AgentAssigner()
        self.builder = DAGBuilder()

        # Execution engine (handles scheduling, parallelism, reflection, retry)
        self.executor = PlannerExecutor(runtime)

    def run(self, goal: str):
        """
        Execute a goal through the full autonomous team pipeline.

        Args:
            goal: Natural language goal description.

        Returns:
            List of finished Task objects with results.
        """
        print("=" * 50)
        print(f"[H20E] Goal: {goal}")
        print("=" * 50)

        # Stage 1: Decompose goal into subtasks via AI
        print("\n[Stage 1] Decomposing goal...")
        subtasks = self.decomposer.decompose(goal)
        print(f"  -> {len(subtasks)} subtasks generated")
        for st in subtasks:
            print(f"    [{st.id}] {st.description}")

        # Stage 2: Assign agents to tasks
        print("\n[Stage 2] Assigning agents...")
        subtasks = self.assigner.assign(subtasks)
        for st in subtasks:
            print(f"    [{st.id}] -> agent={st.agent}")

        # Stage 3: Build DAG (dependency graph)
        print("\n[Stage 3] Building DAG...")
        subtasks = self.builder.build(subtasks)
        for st in subtasks:
            print(f"    [{st.id}] depends={st.depends}")

        # Stage 4: Convert SubTasks to Tasks and execute
        print("\n[Stage 4] Executing tasks with scheduler...")
        tasks = [self._convert(st) for st in subtasks]

        print(f"[Stage 4] Calling executor.execute() with {len(tasks)} tasks: ids={[t.id for t in tasks]}, agents={[(t.id, t.agent) for t in tasks]}")
        finished = self.executor.execute(
            tasks=tasks,
            original_prompt=goal
        )
        print(f"[Stage 4] executor.execute() returned {len(finished)} tasks")

        # Summary
        print("\n" + "=" * 50)
        print("[H20E] Execution Summary")
        print("=" * 50)
        for ft in finished:
            status = "[OK]" if ft.status == "completed" else "[FAIL]"
            print(f"  {status} [{ft.id}] {ft.description} -> {ft.status}")
            if ft.result:
                preview = str(ft.result)[:80]
                print(f"       result: {preview}...")

        return finished

    def _convert(self, subtask: SubTask) -> Task:
        """
        Convert a SubTask (from decompose/assign/build pipeline)
        into a Task (used by PlannerExecutor).
        """
        task = Task(
            id=subtask.id,
            description=subtask.description,
            agent=subtask.agent,
            depends=subtask.depends or []
        )
        return task

