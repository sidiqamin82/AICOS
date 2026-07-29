# Fix Plan — Bugs #1, #2, #3, #4

## Bug #1 — Infinite Tool Loop (DONE)

- [x] `core/ai/engine.py`: Replaced `while True` with `for _ in range(MAX_TOOL_ROUND=8)`, added `raise RuntimeError` after loop

## Bug #2 — Timeout (DONE)

- [x] `core/ai/providers/ollama.py`: Changed timeout default from 300 → 60

## Bug #3 — Bounded retry loops (DONE)

- [x] `core/planner/executor.py` `_execute_task()`: Replaced `while True:` with `for attempt in range(max_retry_iterations + 1):`
- [x] `core/planner/executor.py` `execute()`: Replaced `while True:` with `while len(finished) < len(tasks):`

## Bug #4 — Reflection recursion guard (DONE)

- [x] `core/planner/task.py`: Added `self.reviewed = False` field
- [x] `core/planner/executor.py` `_execute_task()`: Added `if task.reviewed: break` guard before reflection, sets `task.reviewed = True`

## Test

- [ ] Run `python -m tests.test_h10e_executor`
- [ ] Run `python -m tests.test_h10f_pipeline`
- [ ] Run `python -m tests.test_h11c_memory_runtime`
