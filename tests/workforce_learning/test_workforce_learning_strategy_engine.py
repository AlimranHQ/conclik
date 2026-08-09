import asyncio

from app.core.workforce_learning.workforce_learning_strategy_engine import (
    WorkforceLearningStrategyEngine,
)


async def run():
    engine = WorkforceLearningStrategyEngine()

    analysis = {
        "pattern_score": 96.14,
        "priority": "low",
    }

    result = await engine.select(analysis)

    print(result)

    strategy = result["strategy"]

    assert result["status"] == "workforce_learning_strategy_selected"
    assert strategy["selected_strategy"]["name"] == "strategy_beta"
    assert strategy["selected_strategy"]["learning_score"] == 96.88
    assert strategy["strategy_count"] == 3
    assert strategy["pattern_score"] == 96.14
    assert strategy["priority"] == "low"
    assert strategy["mode"] == "continuous_learning_optimization"
    assert (
        strategy["recommendation"]
        == "deploy_selected_learning_strategy"
    )


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Workforce Learning Strategy Engine")
