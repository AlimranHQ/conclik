import asyncio

from app.core.execution_feedback.feedback_strategy_optimizer import (
    FeedbackStrategyOptimizer,
)


async def run():

    optimizer = FeedbackStrategyOptimizer()

    result = await optimizer.optimize(
        {
            "score": 94.89,
        },
        {
            "score": 95.67,
        },
        [
            {
                "name": "strategy_beta",
                "score": 96,
            },
            {
                "name": "strategy_gamma",
                "score": 89,
            },
            {
                "name": "strategy_alpha",
                "score": 84,
            },
        ],
    )

    print(result)

    assert result["status"] == (
        "feedback_strategy_optimized"
    )

    optimization = result["optimization"]

    assert optimization["score"] == 95.32

    assert optimization["recommendation"] == (
        "reinforce_strategy"
    )

    assert optimization["selected_strategy"]["name"] == (
        "strategy_beta"
    )

    assert optimization["strategy_count"] == 3

    assert (
        optimization["selected_strategy"]["optimized_score"]
        == 98.68
    )

    print(
        "PASS | Feedback Strategy Optimizer"
    )


asyncio.run(run())
