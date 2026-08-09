import asyncio

from app.core.workforce_learning.workforce_learning_engine import (
    WorkforceLearningEngine,
)


async def run():
    engine = WorkforceLearningEngine()

    workforce = {
        "performance_score": 95.33,
        "reliability_score": 95.33,
        "coordination_score": 95.67,
        "optimization_score": 98.22,
    }

    result = await engine.learn(workforce)

    print(result)

    learning = result["learning"]

    assert result["status"] == "workforce_learning_completed"
    assert learning["learning_score"] == 96.14
    assert learning["performance_score"] == 95.33
    assert learning["reliability_score"] == 95.33
    assert learning["coordination_score"] == 95.67
    assert learning["optimization_score"] == 98.22
    assert learning["mode"] == "continuous_workforce_learning"
    assert learning["recommendation"] == "retain_learning_strategy"


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Workforce Learning Engine")
