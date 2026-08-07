import asyncio

from app.core.cognitive_optimization.strategy_optimizer import (
    StrategyOptimizer,
)


async def run():

    optimizer = StrategyOptimizer()

    result = await optimizer.optimize(
        [
            {
                "name": "strategy_alpha",
                "score": 82,
            },
            {
                "name": "strategy_beta",
                "score": 96,
            },
            {
                "name": "strategy_gamma",
                "score": 89,
            },
        ]
    )

    print(result)

    assert result["status"] == "strategy_optimized"
    assert result["strategy_count"] == 3

    assert result["selected_strategy"]["name"] == "strategy_beta"
    assert result["selected_strategy"]["score"] == 96

    ranked = result["ranked_strategies"]

    assert ranked[0]["name"] == "strategy_beta"
    assert ranked[1]["name"] == "strategy_gamma"
    assert ranked[2]["name"] == "strategy_alpha"

    print("PASS | Dynamic Strategy Optimizer")


asyncio.run(run())
