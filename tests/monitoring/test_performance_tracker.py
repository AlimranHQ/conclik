from app.core.monitoring.performance_tracker import PerformanceTracker


def test_performance_tracker():
    tracker = PerformanceTracker()

    tracker.record("task_execution", 2.5)
    tracker.record("model_inference", 1.5)
    tracker.record("data_processing", 3.0)

    assert tracker.get_duration("task_execution") == 2.5
    assert tracker.get_duration("model_inference") == 1.5
    assert tracker.get_duration("unknown") == 0.0

    performance = tracker.all_performance()

    assert len(performance) == 3

    average = tracker.average_duration()

    assert average == (2.5 + 1.5 + 3.0) / 3

    status = tracker.status()

    assert status["tracked_operations"] == 3

    print("PASS | Performance Tracker")


if __name__ == "__main__":
    test_performance_tracker()
