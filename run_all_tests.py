#!/usr/bin/env python3
"""
AICOS Test Runner
Supports:
    python run_all_tests.py
    python run_all_tests.py unit
    python run_all_tests.py integration
    python run_all_tests.py ai
    python run_all_tests.py all
"""

from __future__ import annotations

import os
import sys
import shutil
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# ---------------------------------------
# CONFIG
# ---------------------------------------

UNIT_TESTS = [

    "test_h10a_task",
    "test_h10c_planner",
    "test_h10d_parser",
    "test_h15d_parser_robust",

    "test_h11a_conversation",
    "test_h11b_manager",
    "test_h11d_summary",
    "test_h11e_auto_summary",

    "test_h12a_review",
    "test_h12c_retry",
    "test_h12e_self_correct",

    "test_h13a_disk",
    "test_h13b_store",
    "test_h13e_rank",

    "test_h14a_agent",

    "test_h15a_dependency",
    "test_h15b_scheduler",

    "test_h16a_parallel",
    "test_h16c_retry",

    "test_h17a_event_bus",
    "test_h17b_metrics",
    "test_h17c_tracer",

    "test_h18a_message",
    "test_h18b_mailbox",
    "test_h18c_broker",
    "test_h18d_agent_message",

    "test_h19b_router",
    "test_h19d_supervisor_loop",

    "test_h20a_decomposer",
    "test_h20c_assigner",
    "test_h20d_dag_builder",

    "test_h22a_workflow_graph",
    "test_h22b_timeline",

    "test_h23a_serializer",
    "test_h23b_checkpoint",
    "test_h23c_resume",
    "test_h23d_autosave",
    "test_h23e_recovery",
    "test_h23f_versioning",

    "test_h1_tool_core",
    "test_h5_execution",
]

INTEGRATION_TESTS = [

    "test_h14b_registry",
    "test_h14c_orchestrator",
    "test_h20e_autonomous_team",
    "test_h20f_goal_loop",
    "test_h21a_plugin_loader",

]

AI_TESTS = [

    "test_ai",
    "test_ai_config",
    "test_h6_function_call",
    "test_h7a_provider_contract",
    "test_h9_tool_calling",
    "test_h10e_executor",
    "test_h10f_pipeline",
    "test_h11c_memory_runtime",
    "test_h11f_ai_summary",
    "test_h12b_reflection",
    "test_h12d_pipeline",
    "test_h12f_autonomous",
    "test_h13d_retrieval",
    "test_h13f_auto_memory",
    "test_h14d_pipeline",
    "test_h14e_delegate",
    "test_h15c_executor",
    "test_h19c_ai_router",
    "test_h20b_ai_decomposer",

]

SKIPPED = [

    "test_chat",
    "test_config",
    "test_doctor",
    "test_executor",
    "test_framework",
    "test_agent",

    "test_h13c_search",
    "test_h16b_fault_tolerance",
    "test_h18e_collaboration",
    "test_h19a_supervisor",

    "test_h22c_dashboard",

    "test_h5_function_call",
    "test_h3_tool_calling",
    "test_h4_ai_loop",
    "test_h7_tool_loop",
    "test_h8_chat",
    "test_h8_loop",
    "test_h2_tool_execution",

]

TIMEOUT = {

    "unit": 60,
    "integration": 90,
    "ai": 180,

}


# ----------------------------------------------------
# Helpers
# ----------------------------------------------------


def cleanup():

    cp = ROOT / "checkpoints"

    if cp.exists():

        shutil.rmtree(cp)

    cp.mkdir(exist_ok=True)

    pycache = list(ROOT.rglob("__pycache__"))

    for p in pycache:

        shutil.rmtree(p, ignore_errors=True)


def run_test(name, timeout):

    start = time.time()

    try:

        result = subprocess.run(

            [

                sys.executable,

                "-m",

                f"tests.{name}"

            ],

            cwd=ROOT,

            timeout=timeout,

            capture_output=True,

            text=True,

        )

        duration = time.time() - start

        ok = result.returncode == 0

        return ok, duration, result.stdout, result.stderr

    except subprocess.TimeoutExpired:

        duration = time.time() - start

        return False, duration, "", "TIMEOUT"
# ----------------------------------------------------
# Runner
# ----------------------------------------------------


def run_tier(tier_name, tests):

    timeout = TIMEOUT[tier_name]

    total = len(tests)

    passed = 0

    failed = []

    print()
    print("=" * 60)
    print(f"  TIER: {tier_name.upper()}  ({total} tests)")
    print("=" * 60)
    print()

    for i, test in enumerate(tests, start=1):

        cleanup()

        ok, duration, out, err = run_test(

            test,

            timeout,

        )

        if ok:

            passed += 1

            print(

                f"  [{i}/{total}] {test} [PASS] "

                f"({duration:.2f}s)"

            )

        else:

            failed.append(test)

            if err == "TIMEOUT":

                print(

                    f"  [{i}/{total}] {test} "

                    f"[TIMEOUT] (>"

                    f"{timeout}s)"

                )

            else:

                print(

                    f"  [{i}/{total}] {test} "

                    f"[FAIL] ({duration:.2f}s)"

                )

                if out.strip():

                    print(out)

                if err.strip():

                    print(err)

        sys.stdout.flush()

    print()
    print("=" * 60)
    print(

        f"  FINAL: {passed}/{total} "

        f"passed, {len(failed)} failed"

    )

    print("=" * 60)

    if failed:

        print()
        print("FAILED TESTS:")

        for test in failed:

            print(f"  - {test}")

    if SKIPPED:

        print()
        print("SKIPPED:")

        for test in SKIPPED:

            print(f"  - {test}")

    print()

    return failed


# ----------------------------------------------------
# Main
# ----------------------------------------------------


def main():

    arg = "all"

    if len(sys.argv) > 1:

        arg = sys.argv[1].lower()

    failed = []

    if arg == "unit":

        failed.extend(

            run_tier(

                "unit",

                UNIT_TESTS,

            )

        )

    elif arg == "integration":

        failed.extend(

            run_tier(

                "integration",

                INTEGRATION_TESTS,

            )

        )

    elif arg == "ai":

        failed.extend(

            run_tier(

                "ai",

                AI_TESTS,

            )

        )

    elif arg == "all":

        failed.extend(

            run_tier(

                "unit",

                UNIT_TESTS,

            )

        )

        failed.extend(

            run_tier(

                "integration",

                INTEGRATION_TESTS,

            )

        )

        failed.extend(

            run_tier(

                "ai",

                AI_TESTS,

            )

        )

    else:

        print()

        print(

            "Usage:"

        )

        print(

            "  python run_all_tests.py"

        )

        print(

            "  python run_all_tests.py unit"

        )

        print(

            "  python run_all_tests.py integration"

        )

        print(

            "  python run_all_tests.py ai"

        )

        print(

            "  python run_all_tests.py all"

        )

        sys.exit(1)

    if failed:

        sys.exit(1)

    sys.exit(0)


if __name__ == "__main__":

    main()
