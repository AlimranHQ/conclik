from app.core.execution_engine.execution_engine import ExecutionEngine
from app.core.execution_engine.task_dispatcher import TaskDispatcher


def test_task_dispatcher():
    engine = ExecutionEngine()
    engine.start()

    dispatcher = TaskDispatcher(engine)

    result = dispatcher.dispatch(
        {
            "task": "sync_cluster",
            "priority": "normal",
        }
    )

    assert result["status"] == "accepted"
    assert result["execution_id"] == 1

    status = dispatcher.status()

    assert status["running"] is True
    assert status["executed"] == 1

    print("PASS | Task Dispatcher")


if __name__ == "__main__":
    test_task_dispatcher()
