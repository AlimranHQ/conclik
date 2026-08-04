from app.core.fault_tolerance.failure_detector import FailureDetector


def test_failure_detector():
    detector = FailureDetector()

    first = detector.report("worker-1")
    second = detector.report("worker-1")
    third = detector.report("worker-2")

    assert first["failures"] == 1
    assert second["failures"] == 2
    assert third["failures"] == 1

    assert detector.failures("worker-1") == 2
    assert detector.failures("worker-2") == 1

    status = detector.status()

    assert status["tracked_workers"] == 2
    assert status["total_failures"] == 3

    print("PASS | Failure Detector")


if __name__ == "__main__":
    test_failure_detector()
