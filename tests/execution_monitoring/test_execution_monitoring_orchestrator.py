import asyncio

from app.core.execution_monitoring.execution_monitoring_orchestrator import (
    ExecutionMonitoringOrchestrator,
)


async def test_execution_monitoring_orchestrator():
    context = {
        "execution_state": "execution_started",
        "learning": {"score": 96},
        "performance": {"score": 95},
        "coordination": {"score": 94},
        "autonomy": {"score": 97},
        "optimization": {"score": 96},
    }

    orchestrator = ExecutionMonitoringOrchestrator()
    result = await orchestrator.run(context)

    print(result)

    monitoring = result["monitoring"]["monitoring"]
    performance = result["performance"]["analysis"]
    deviation = result["deviation"]["deviation"]
    health = result["health"]["health"]
    decision = result["decision"]["decision"]

    assert result["status"] == "execution_monitoring_completed"

    assert monitoring["score"] >= 90
    assert monitoring["health"] == "stable"
    assert monitoring["monitoring_ready"] is True

    assert performance["performance_score"] >= 90
    assert performance["efficiency"] == "high"

    assert deviation["deviation"] <= 5
    assert deviation["severity"] == "low"

    assert health["health_score"] >= 90
    assert health["health"] == "excellent"

    assert decision["score"] >= 90
    assert decision["action"] == "continue_execution"
    assert decision["status"] == "execution_monitoring_approved"
    assert decision["priority"] == "low"

    print("Monitoring Score:", monitoring["score"])
    print("Performance Score:", performance["performance_score"])
    print("Health Score:", health["health_score"])
    print("Decision Score:", decision["score"])
    print("Action:", decision["action"])
    print("PASS MARK: 90+")
    print("PASS | Enterprise Execution Monitoring Orchestrator")


if __name__ == "__main__":
    asyncio.run(test_execution_monitoring_orchestrator())
