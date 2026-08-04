from app.core.fault_tolerance.fault_tolerance_coordinator import (
    FaultToleranceCoordinator,
)


def test_fault_tolerance_coordinator():
    coordinator = FaultToleranceCoordinator()

    retry_task = {
        "id": "task-1",
        "attempts": 0,
    }

    result = coordinator.handle_failure(
        "worker-1",
        retry_task,
    )

    assert result["status"] == "retry"
    assert result["task"]["attempts"] == 1

    failed_task = {
        "id": "task-2",
        "attempts": 3,
    }

    result = coordinator.handle_failure(
        "worker-1",
        failed_task,
    )

    assert result["status"] == "failed"

    status = coordinator.status()

    assert status["failure"]["tracked_workers"] == 1
    assert status["dead_letter"]["queued_tasks"] == 1

    print("PASS | Fault Tolerance Coordinator")


if __name__ == "__main__":
    test_fault_tolerance_coordinator()
