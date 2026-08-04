from app.core.fault_tolerance.retry_policy import RetryPolicy
from app.core.fault_tolerance.failure_detector import FailureDetector
from app.core.fault_tolerance.recovery_manager import RecoveryManager


def test_recovery_manager():
    retry = RetryPolicy(max_retries=3)
    detector = FailureDetector()

    manager = RecoveryManager(
        retry_policy=retry,
        failure_detector=detector,
    )

    task = {
        "id": "task-1",
        "attempts": 0,
    }

    result = manager.recover("worker-1", task)

    assert result["status"] == "retry"
    assert result["task"]["attempts"] == 1

    assert detector.failures("worker-1") == 1

    failed_task = {
        "id": "task-2",
        "attempts": 3,
    }

    failed = manager.recover("worker-1", failed_task)

    assert failed["status"] == "failed"
    assert detector.failures("worker-1") == 2

    print("PASS | Recovery Manager")


if __name__ == "__main__":
    test_recovery_manager()
