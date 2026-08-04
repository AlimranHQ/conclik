import asyncio

from app.core.master_runtime.integration.runtime_integration import (
    runtime_integration,
)


print("=== Master Runtime Integration Test ===")


async def main():

    result = await runtime_integration.run(
        {
            "status": "completed",
            "score": 100,
            "optimization_required": False,
            "goal": "Build Conclik AI Operating System",
        }
    )

    print(result)

    assert result["status"] == "runtime_integrated"

    assert (
        result["intelligence"]["status"]
        == "intelligence_completed"
    )

    assert (
        result["decision"]["status"]
        == "decision_completed"
    )

    assert (
        result["action"]["status"]
        == "action_completed"
    )

    print("PASS | Master Runtime Integration working")


asyncio.run(main())
