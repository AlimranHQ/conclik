import asyncio

from app.core.runtime_intelligence.intelligence_engine import (
    intelligence_engine,
)


print("=== Runtime Intelligence Engine Test ===")


async def main():

    result = await intelligence_engine.run(
        {
            "status": "execution_completed",
            "goal": "Build Conclik AI Operating System",
        }
    )

    print(result)

    assert result["status"] == "intelligence_ready"
    assert result["score"] == 100
    assert result["optimization_required"] is False

    print("PASS | Runtime Intelligence Engine working")


asyncio.run(main())
