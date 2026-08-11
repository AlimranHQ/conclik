import asyncio

from app.core.execution_monitoring.execution_health_evaluator import (
    ExecutionHealthEvaluator,
)


async def test_execution_health_evaluator():
    context = {
        "monitoring": {"score": 95.6},
        "performance": {"score": 95.0},
        "deviation": {"deviation": 2},
    }

    evaluator = ExecutionHealthEvaluator()
    result = await evaluator.evaluate(context)

    print(result)

    health = result["health"]

    assert result["status"] == "execution_health_evaluated"
    assert health["health_score"] >= 90
    assert health["monitoring_score"] == 95.6
    assert health["performance_score"] == 95.0
    assert health["deviation"] == 2
    assert health["health"] == "excellent"
    assert health["recommendation"] == "maintain_execution_health"
    assert health["execution_state"] == "execution_started"


if __name__ == "__main__":
    asyncio.run(test_execution_health_evaluator())
    print("PASS | Execution Health Evaluator")
