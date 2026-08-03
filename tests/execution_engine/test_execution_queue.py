from app.core.execution_engine.execution_queue import ExecutionQueue


def test_execution_queue():
    queue = ExecutionQueue()

    first = queue.enqueue(
        {
            "task": "sync_cluster",
        }
    )

    second = queue.enqueue(
        {
            "task": "backup_runtime",
        }
    )

    assert first["status"] == "queued"
    assert second["size"] == 2

    assert queue.size() == 2

    task = queue.dequeue()

    assert task["task"] == "sync_cluster"
    assert queue.size() == 1

    status = queue.status()

    assert status["queued"] == 1

    print("PASS | Execution Queue")


if __name__ == "__main__":
    test_execution_queue()
