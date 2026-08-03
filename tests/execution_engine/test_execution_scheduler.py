from app.core.execution_engine.execution_queue import ExecutionQueue
from app.core.execution_engine.execution_scheduler import ExecutionScheduler


def test_execution_scheduler():
    queue = ExecutionQueue()
    scheduler = ExecutionScheduler(queue)

    result = scheduler.schedule(
        {
            "task": "deploy_cluster",
            "priority": "high",
        }
    )

    assert result["status"] == "queued"
    assert result["size"] == 1

    task = scheduler.next_task()

    assert task["task"] == "deploy_cluster"
    assert task["priority"] == "high"

    status = scheduler.status()

    assert status["queued"] == 0

    print("PASS | Execution Scheduler")


if __name__ == "__main__":
    test_execution_scheduler()
