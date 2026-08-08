import asyncio

from app.core.workforce_coordination.workforce_coordination_decision_engine import (
    WorkforceCoordinationDecisionEngine,
)


async def run():
    engine = WorkforceCoordinationDecisionEngine()

    result = await engine.decide(
        coordination_score=95.0,
        selected_worker="worker_beta",
        selected_load=35,
        conflict_detected=False,
    )

    print(result)

    decision = result["decision"]

    assert result["status"] == "workforce_coordination_decision_ready"
    assert decision["score"] == 86.67
    assert decision["action"] == "execute_with_coordination_monitoring"
    assert decision["status"] == "coordination_monitored"
    assert decision["priority"] == "medium"
    assert decision["selected_worker"] == "worker_beta"
    assert decision["selected_load"] == 35
    assert decision["conflict_detected"] is False


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Workforce Coordination Decision Engine")
