from app.core.execution_engine.execution_engine import ExecutionEngine
from app.core.execution_engine.task_dispatcher import TaskDispatcher
from app.core.execution_engine.worker_manager import WorkerManager
from app.core.execution_engine.execution_queue import ExecutionQueue
from app.core.execution_engine.execution_scheduler import ExecutionScheduler
from app.core.execution_engine.execution_coordinator import ExecutionCoordinator


def test_execution_coordinator():
    engine = ExecutionEngine()
    engine.start()

    dispatcher = TaskDispatcher(engine)

    workers = WorkerManager()
    workers.register("worker-1")

    queue = ExecutionQueue()
    scheduler = ExecutionScheduler(queue)

    coordinator = ExecutionCoordinator(
        engine,
        dispatcher,
        workers,
        scheduler,
    )

    result = coordinator.submit(
        {
            "task": "deploy_cluster",
            "priority": "high",
        }
    )

    assert result["status"] == "accepted"
    assert result["execution_id"] == 1

    status = coordinator.status()

    assert status["engine"]["running"] is True
    assert status["engine"]["executed"] == 1
    assert status["workers"]["workers"] == 1
    assert status["scheduler"]["queued"] == 0

    print("PASS | Execution Coordinator")


if __name__ == "__main__":
    test_execution_coordinator()
