import asyncio

from app.core.strategic_intelligence.long_term_strategy_optimizer import (
    LongTermStrategyOptimizer,
)


async def run():

    optimizer = LongTermStrategyOptimizer()

    result = await optimizer.optimize(
        {
            "score": 95.45,
            "posture": "proactive",
        },
        {
            "score": 95.45,
            "priority": "high",
        },
        {
            "score": 7.53,
            "level": "low",
        },
        {
            "score": 95.45,
            "horizon": "near_term",
        },
    )

    print(result)

    assert result["status"] == (
        "long_term_strategy_optimized"
    )

    optimization = result["optimization"]

    assert optimization["score"] == 95.0

    assert optimization["horizon"] == (
        "long_term"
    )

    assert optimization["mode"] == (
        "strategic_growth"
    )

    assert optimization["recommendation"] == (
        "commit_to_long_term_strategy"
    )

    assert optimization["strategy_score"] == (
        95.45
    )

    assert optimization["opportunity_score"] == (
        95.45
    )

    assert optimization["risk_score"] == (
        7.53
    )

    assert optimization["foresight_score"] == (
        95.45
    )

    print(
        "PASS | Long-Term Strategy Optimizer"
    )


asyncio.run(run())
