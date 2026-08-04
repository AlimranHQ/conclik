from app.core.worker_pool.worker_health import WorkerHealth


def test_worker_health():
    health = WorkerHealth()

    first = health.update("worker-1", True)
    second = health.update("worker-2", False)

    assert first["status"] == "updated"
    assert second["status"] == "updated"

    assert health.is_healthy("worker-1") is True
    assert health.is_healthy("worker-2") is False

    status = health.status()

    assert status["workers"] == 2
    assert status["healthy"] == 1

    print("PASS | Worker Health")


if __name__ == "__main__":
    test_worker_health()
