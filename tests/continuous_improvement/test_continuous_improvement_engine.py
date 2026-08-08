import asyncio

from app.core.continuous_improvement.continuous_improvement_engine import (
    ContinuousImprovementEngine,
)


async def run():

    engine = ContinuousImprovementEngine()

    result = await engine.improve()

    print(result)

    improvement = result["improvement"]

    assert result["status"] == "continuous_improvement_completed"
    assert improvement["score"] == 95.02
    assert improvement["score"] >= 90
    assert improvement["mode"] == "continuous_optimization"
    assert improvement["recommendation"] == "apply_incremental_improvements"

    print("PASS | Continuous Improvement Engine")


if __name__ == "__main__":
    asyncio.run(run())
