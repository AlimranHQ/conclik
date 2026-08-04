import asyncio

from app.core.runtime_intelligence.coordinator.intelligence_coordinator import (
    intelligence_coordinator,
)


print("=== Runtime Intelligence Coordinator Test ===")


async def main():

    result = await intelligence_coordinator.run(
        {
            "status": "execution_completed",
            "goal": "Build Conclik AI Operating System",
        }
    )

    print(result)

    assert result["status"] == "intelligence_completed"

    assert (
        result["feedback"]["status"]
        == "feedback_completed"
    )

    assert (
        result["adaptive"]["status"]
        == "adaptive_connected"
    )

    print("PASS | Runtime Intelligence Coordinator working")


asyncio.run(main())
