from app.core.load_balancer.resource_tracker import ResourceTracker


def test_resource_tracker():
    tracker = ResourceTracker()

    tracker.update_load("worker-1", 5)
    tracker.update_load("worker-2", 2)
    tracker.update_load("worker-3", 8)

    assert tracker.get_load("worker-1") == 5
    assert tracker.get_load("worker-2") == 2
    assert tracker.get_load("worker-3") == 8
    assert tracker.get_load("worker-unknown") == 0

    loads = tracker.all_loads()

    assert len(loads) == 3

    status = tracker.status()

    assert status["tracked_workers"] == 3

    print("PASS | Resource Tracker")


if __name__ == "__main__":
    test_resource_tracker()
