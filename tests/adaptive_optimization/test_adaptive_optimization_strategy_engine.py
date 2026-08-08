import asyncio

from app.core.adaptive_optimization.adaptive_optimization_strategy_engine import (
    AdaptiveOptimizationStrategyEngine,
)


async def run():

    engine = AdaptiveOptimizationStrategyEngine()

    result = await engine.select()

    print(result)

    strategy = result["strategy"]

    assert result["status"] == "adaptive_optimization_strategy_selected"

    assert strategy["selected_strategy"]["name"] == "strategy_beta"
    assert strategy["selected_strategy"]["base_score"] == 96.0
    assert strategy["selected_strategy"]["optimized_score"] == 99.69

    assert strategy["ranked_strategies"][1]["name"] == "strategy_gamma"
    assert strategy["ranked_strategies"][2]["name"] == "strategy_alpha"

    assert strategy["strategy_count"] == 3
    assert strategy["optimization_gap"] == 7.38
    assert strategy["priority"] == "high"
    assert strategy["mode"] == "aggressive_optimization"

    print("PASS | Adaptive Optimization Strategy Engine")


if __name__ == "__main__":
    asyncio.run(run())
