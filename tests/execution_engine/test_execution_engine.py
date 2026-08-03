from app.core.execution_engine.execution_engine import ExecutionEngine


def test_execution_engine():
    engine = ExecutionEngine()

    start = engine.start()
    assert start["status"] == "running"

    result = engine.execute(
        {
            "task": "deploy_cluster",
        }
    )

    assert result["status"] == "accepted"
    assert result["execution_id"] == 1

    status = engine.status()
    assert status["running"] is True
    assert status["executed"] == 1

    stop = engine.stop()
    assert stop["status"] == "stopped"
    assert stop["executed"] == 1

    print("PASS | Execution Engine")


if __name__ == "__main__":
    test_execution_engine()
