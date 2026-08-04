import subprocess
import sys

print("=== Conclik Full Regression Suite ===")

tests = [
    "tests/master_runtime/e2e/runtime_pipeline_e2e_test.py",
    "tests/runtime_stabilization/runtime_logger_test.py",
    "tests/runtime_stabilization/error_handler/error_handler_test.py",
    "tests/runtime_stabilization/error_handler/error_logger_integration_test.py",
    "tests/runtime_stabilization/config/config_manager_test.py",
    "tests/runtime_stabilization/benchmark/performance_benchmark_test.py",
    "tests/runtime_stabilization/dashboard/runtime_health_dashboard_test.py",
]

failed = []

for test in tests:

    print(f"\nRunning: {test}")

    result = subprocess.run(
        [sys.executable, test],
        env={"PYTHONPATH": "."}
    )

    if result.returncode != 0:
        failed.append(test)

print("\n==============================")

if failed:
    print("FAILED TESTS:")
    for test in failed:
        print("-", test)
    raise SystemExit(1)

print("ALL REGRESSION TESTS PASSED")
