from app.core.worker_pool.worker_pool import WorkerPool


def test_worker_pool():
    pool = WorkerPool()

    first = pool.register("worker-1")
    second = pool.register("worker-2")

    assert first["status"] == "registered"
    assert second["status"] == "registered"

    worker1 = pool.acquire()
    worker2 = pool.acquire()

    assert worker1["id"] == "worker-1"
    assert worker2["id"] == "worker-2"

    status = pool.status()

    assert status["workers"] == 2
    assert status["available"] == 2

    print("PASS | Worker Pool")


if __name__ == "__main__":
    test_worker_pool()
