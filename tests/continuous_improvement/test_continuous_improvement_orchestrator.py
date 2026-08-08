import asyncio

from app.core.continuous_improvement.continuous_improvement_orchestrator import (
    ContinuousImprovementOrchestrator,
)


async def run():

    orchestrator = ContinuousImprovementOrchestrator()

    result = await orchestrator.run()

    print(result)

    improvement = result["improvement"]["improvement"]
    gaps = result["gaps"]["analysis"]
    plan = result["plan"]["plan"]
    execution = result["execution"]["execution"]
    verification = result["verification"]["verification"]

    assert result["status"] == "continuous_improvement_completed"

    assert improvement["score"] == 95.02
    assert improvement["score"] >= 90

    assert gaps["largest_gap_area"] == "execution"
    assert gaps["largest_gap"] == 2.22

    assert plan["target_area"] == "execution"
    assert plan["priority"] == "high"

    assert execution["success"] is True
    assert execution["result"] == "improvement_action_applied"

    assert verification["before_score"] == 93.78
    assert verification["after_score"] == 96.0
    assert verification["improvement_delta"] == 2.22
    assert verification["passed"] is True
    assert verification["after_score"] >= 90
    assert verification["improvement_delta"] > 0

    print("PASS | Enterprise Continuous Improvement Orchestrator")


if __name__ == "__main__":
    asyncio.run(run())
