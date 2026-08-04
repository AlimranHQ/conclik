import asyncio

from app.core.autonomous_decision.decision_engine import (
    decision_engine,
)


print("=== Autonomous Decision Engine Test ===")


async def main():

    result = await decision_engine.run(
        {
            "score": 100,
            "optimization_required": False,
        }
    )

    print(result)

    assert result["status"] == "decision_ready"
    assert result["decision"] == "continue"

    result2 = await decision_engine.run(
        {
            "score": 50,
            "optimization_required": True,
        }
    )

    print(result2)

    assert result2["decision"] == "optimize"

    print("PASS | Decision Engine working")


asyncio.run(main())
