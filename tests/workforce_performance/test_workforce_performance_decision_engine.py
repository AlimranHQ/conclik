import asyncio

from app.core.workforce_performance.workforce_performance_decision_engine import (
    WorkforcePerformanceDecisionEngine,
)


async def run():
    engine = WorkforcePerformanceDecisionEngine()

    performance = {
        "average_score": 95.33,
    }

    analysis = {
        "performance_gap": 6.0,
    }

    reliability = {
        "average_reliability": 95.33,
    }

    reassignment = {
        "reassignment_required": True,
    }

    result = await engine.decide(
        performance,
        analysis,
        reliability,
        reassignment,
    )

    print(result)

    decision = result["decision"]

    assert result["status"] == "workforce_performance_decision_ready"
    assert decision["score"] == 94.89
    assert decision["action"] == "execute_worker_reassignment"
    assert decision["status"] == "reassignment_authorized"
    assert decision["priority"] == "high"
    assert decision["average_performance"] == 95.33
    assert decision["performance_gap"] == 6.0
    assert decision["average_reliability"] == 95.33
    assert decision["reassignment_required"] is True


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Workforce Performance Decision Engine")
