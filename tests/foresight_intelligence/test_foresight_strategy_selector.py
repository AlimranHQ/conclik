import asyncio

from app.core.foresight_intelligence.foresight_strategy_selector import (
    ForesightStrategySelector,
)


async def run():

    selector = ForesightStrategySelector()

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
            "best_score": 99.45,
            "expected_score": 95.45,
            "worst_score": 87.45,
            "risk_gap": 12.0,
            "stability": "moderate",
            "preferred_scenario": "expected_case",
        },
    )

    print(result)

    assert result["status"] == (
        "foresight_strategy_selected"
    )

    assert result["strategy_count"] == 3

    assert result["preferred_scenario"] == (
        "expected_case"
    )

    assert result["stability"] == (
        "moderate"
    )

    selected = result["selected_strategy"]

    assert selected["name"] == (
        "strategy_beta"
    )

    assert selected["base_score"] == 96

    assert selected["adjusted_score"] == 100.53

    ranked = result["ranked_strategies"]

    assert ranked[0]["name"] == (
        "strategy_beta"
    )

    assert ranked[1]["name"] == (
        "strategy_gamma"
    )

    assert ranked[2]["name"] == (
        "strategy_alpha"
    )

    print(
        "PASS | Foresight Strategy Selector"
    )


asyncio.run(run())
