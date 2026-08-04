import asyncio

from app.core.master_runtime.integration.runtime_integration import (
    runtime_integration,
)


print("=== Runtime Pipeline E2E Test ===")


async def run_case(name, payload):

    result = await runtime_integration.run(payload)

    print(f"{name}: {result}")

    assert result["status"] == "runtime_integrated"
    assert result["intelligence"]["status"] == "intelligence_completed"
    assert result["decision"]["status"] == "decision_completed"
    assert result["action"]["status"] == "action_completed"


async def main():

    await run_case(
        "Normal",
        {
            "status": "completed",
            "score": 100,
            "optimization_required": False,
        },
    )

    await run_case(
        "Optimization",
        {
            "status": "completed",
            "score": 60,
            "optimization_required": True,
        },
    )

    await run_case(
        "Recovery",
        {
            "status": "failed",
            "score": 0,
            "optimization_required": True,
        },
    )

    print("PASS | Runtime Pipeline E2E")


asyncio.run(main())
