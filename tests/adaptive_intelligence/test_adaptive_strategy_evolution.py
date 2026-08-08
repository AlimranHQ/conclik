import asyncio

from app.core.adaptive_intelligence.adaptive_strategy_evolution import (
    AdaptiveStrategyEvolution,
)


async def run():

    engine = AdaptiveStrategyEvolution()

    result = await engine.evolve(
        [
            {
                "name": "strategy_alpha",
                "score": 84,
            },
            {
                "name": "strategy_beta",
                "score": 96,
            },
            {
                "name": "strategy_gamma",
                "score": 89,
            },
        ],
        {
            "score": 95,
            "mode": "continuous_adaptation",
        },
    )

    print(result)

    assert result["status"] == "strategy_evolved"
    assert result["strategy_count"] == 3

    selected = result["selected_strategy"]

    assert selected["name"] == "strategy_beta"
    assert selected["base_score"] == 96
    assert selected["evolved_score"] == 100
    assert selected["adaptation_score"] == 95

    evolved = result["evolved_strategies"]

    assert evolved[0]["name"] == "strategy_beta"
    assert evolved[1]["name"] == "strategy_gamma"
    assert evolved[2]["name"] == "strategy_alpha"

    print("PASS | Adaptive Strategy Evolution")


asyncio.run(run())
