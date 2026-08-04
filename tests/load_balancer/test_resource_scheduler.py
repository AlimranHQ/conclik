from app.core.load_balancer.resource_scheduler import ResourceScheduler


def test_resource_scheduler():
    scheduler = ResourceScheduler()

    scheduler.update_worker("worker-1", 5)
    scheduler.update_worker("worker-2", 2)
    scheduler.update_worker("worker-3", 8)

    selected = scheduler.schedule()

    assert selected == "worker-2"

    status = scheduler.status()

    assert status["strategy"] == "least_loaded"
    assert status["workers"] == 3

    print("PASS | Resource Scheduler")


if __name__ == "__main__":
    test_resource_scheduler()
