import asyncio

from app.core.autonomous_decision.coordinator.decision_coordinator import (
    decision_coordinator,
)


print("=== Autonomous Decision Coordinator Test ===")


async def main():

    result = await decision_coordinator.run(
        {
            "status": "completed",
            "score": 100,
            "optimization_required": False,
        }
    )

    print(result)

    assert (
        result["status"]
        == "decision_completed"
    )

    assert (
        result["decision"]["status"]
        == "decision_ready"
    )

    assert (
        result["rules"]["status"]
        == "rules_evaluated"
    )

    assert (
        result["strategy"]["status"]
        == "strategy_selected"
    )

    assert (
        result["action"]["status"]
        == "action_resolved"
    )

    print(
        "PASS | Autonomous Decision Coordinator working"
    )


asyncio.run(main())
