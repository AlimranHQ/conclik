import asyncio

from app.core.predictive_intelligence.predictive_strategy_selector import (
    PredictiveStrategySelector,
)


async def run():

    selector = PredictiveStrategySelector()

    result = await selector.select(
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
            "score": 95.45,
        },
        {
            "risk_score": 1.8,
        },
    )

    print(result)

    assert result["status"] == (
        "predictive_strategy_selected"
    )

    assert result["prediction_score"] == 95.45
    assert result["risk_score"] == 1.8
    assert result["strategy_count"] == 3

    selected = result["selected_strategy"]

    assert selected["name"] == "strategy_beta"
    assert selected["base_score"] == 96
    assert selected["adjusted_score"] == 100.68

    ranked = result["ranked_strategies"]

    assert ranked[0]["name"] == "strategy_beta"
    assert ranked[1]["name"] == "strategy_gamma"
    assert ranked[2]["name"] == "strategy_alpha"

    print(
        "PASS | Predictive Strategy Selector"
    )


asyncio.run(run())
