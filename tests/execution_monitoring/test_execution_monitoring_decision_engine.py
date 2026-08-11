import asyncio

from app.core.execution_monitoring.execution_monitoring_decision_engine import (
    ExecutionMonitoringDecisionEngine,
)


async def test_execution_monitoring_decision_engine():
    context = {
        "monitoring": {"score": 95.6},
        "performance": {"score": 95.0},
        "deviation": {"deviation": 2},
        "health": {"health_score": 96.2},
    }

    engine = ExecutionMonitoringDecisionEngine()
    result = await engine.decide(context)

    print(result)

    decision = result["decision"]

    assert result["status"] == "execution_monitoring_decision_ready"
    assert decision["score"] >= 90
    assert decision["action"] == "continue_execution"
    assert decision["status"] == "execution_monitoring_approved"
    assert decision["priority"] == "low"
    assert decision["monitoring_score"] == 95.6
    assert decision["performance_score"] == 95.0
    assert decision["health_score"] == 96.2
    assert decision["deviation"] == 2
    assert decision["execution_state"] == "execution_started"


if __name__ == "__main__":
    asyncio.run(test_execution_monitoring_decision_engine())
    print("PASS | Execution Monitoring Decision Engine")
