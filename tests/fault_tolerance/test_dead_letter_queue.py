from app.core.fault_tolerance.dead_letter_queue import DeadLetterQueue


def test_dead_letter_queue():
    dlq = DeadLetterQueue()

    first = dlq.push({
        "id": "task-1",
        "reason": "max_retries_exceeded",
    })

    second = dlq.push({
        "id": "task-2",
        "reason": "worker_unavailable",
    })

    assert first["status"] == "queued"
    assert second["size"] == 2

    items = dlq.items()

    assert len(items) == 2
    assert items[0]["id"] == "task-1"
    assert items[1]["id"] == "task-2"

    status = dlq.status()

    assert status["queued_tasks"] == 2

    print("PASS | Dead Letter Queue")


if __name__ == "__main__":
    test_dead_letter_queue()
