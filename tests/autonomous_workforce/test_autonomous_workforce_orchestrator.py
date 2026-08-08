import asyncio

from app.core.autonomous_workforce.autonomous_workforce_orchestrator import (
    AutonomousWorkforceOrchestrator,
)


async def run():
    orchestrator = AutonomousWorkforceOrchestrator()

    result = await orchestrator.run()

    print(result)

    assert result["status"] == "autonomous_workforce_completed"

    workforce = result["workforce"]["workforce"]
    capacity = result["capacity"]["capacity"]
    strategy = result["strategy"]["strategy"]
    decision = result["decision"]["decision"]

    assert workforce["readiness_score"] >= 90
    assert capacity["capacity_foundation_score"] >= 90
    assert strategy["strategy_score"] >= 90
    assert decision["score"] >= 90
    assert decision["target_workers"] == 500
    assert decision["status"] == "scaling_authorized"

    print("PASS | Enterprise Autonomous Workforce Orchestrator")


if __name__ == "__main__":
    asyncio.run(run())
