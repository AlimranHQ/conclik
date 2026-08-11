import asyncio

from app.core.execution_monitoring.execution_monitoring_engine import (
    ExecutionMonitoringEngine,
)


async def test_execution_monitoring_engine():
    context = {
        "learning": {"score": 96},
        "performance": {"score": 95},
        "coordination": {"score": 94},
        "autonomy": {"score": 97},
        "optimization": {"score": 96},
    }

    engine = ExecutionMonitoringEngine()
    result = await engine.monitor(context)

    print(result)

    monitoring = result["monitoring"]

    assert result["status"] == (
        "execution_monitoring_completed"
    )
    assert monitoring["score"] == 95.6
    assert monitoring["health"] == "stable"
    assert monitoring["deviation"] == "low"
    assert monitoring["recommendation"] == (
        "continue_execution_monitoring"
    )
    assert monitoring["execution_state"] == "execution_started"
    assert monitoring["monitoring_ready"] is True


if __name__ == "__main__":
    asyncio.run(test_execution_monitoring_engine())
    print("PASS | Execution Monitoring Engine")
