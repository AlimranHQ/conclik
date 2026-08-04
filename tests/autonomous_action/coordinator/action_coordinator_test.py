import asyncio

from app.core.autonomous_action.coordinator.action_coordinator import (
    action_coordinator,
)


print("=== Autonomous Action Coordinator Test ===")


async def main():

    result = await action_coordinator.run(
        {
            "action": "optimize_runtime",
        }
    )

    print(result)

    assert result["status"] == "action_completed"

    assert result["dispatch"]["status"] == "action_dispatched"
    assert result["execution"]["status"] == "action_executed"
    assert result["routing"]["status"] == "command_routed"
    assert result["recovery"]["status"] == "recovery_completed"

    print("PASS | Autonomous Action Coordinator working")


asyncio.run(main())
