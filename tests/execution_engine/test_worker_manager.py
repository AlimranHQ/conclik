from app.core.execution_engine.worker_manager import WorkerManager


def test_worker_manager():
    manager = WorkerManager()

    first = manager.register("worker-1")
    second = manager.register("worker-2")

    assert first["status"] == "registered"
    assert second["status"] == "registered"

    workers = manager.workers()

    assert len(workers) == 2
    assert "worker-1" in workers
    assert "worker-2" in workers

    status = manager.status()

    assert status["workers"] == 2

    print("PASS | Worker Manager")


if __name__ == "__main__":
    test_worker_manager()
