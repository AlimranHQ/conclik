import asyncio

from app.core.meta_reasoning.reasoning_strategy_selector import (
    ReasoningStrategySelector,
)


async def run():

    selector = ReasoningStrategySelector()

    result = await selector.select(
        [
            {
                "name": "analytical_reasoning",
                "score": 84,
            },
            {
                "name": "adaptive_reasoning",
                "score": 96,
            },
            {
                "name": "exploratory_reasoning",
                "score": 88,
            },
        ],
        {
            "score": 95,
        },
    )

    print(result)

    assert result["status"] == "reasoning_strategy_selected"
    assert result["strategy_count"] == 3

    selected = result["selected_strategy"]

    assert selected["name"] == "adaptive_reasoning"
    assert selected["base_score"] == 96
    assert selected["adjusted_score"] == 95.7

    ranked = result["ranked_strategies"]

    assert ranked[0]["name"] == "adaptive_reasoning"
    assert ranked[1]["name"] == "exploratory_reasoning"
    assert ranked[2]["name"] == "analytical_reasoning"

    print("PASS | Reasoning Strategy Selector")


asyncio.run(run())
