import asyncio

from app.core.strategic_intelligence.strategy_priority_engine import (
    StrategyPriorityEngine,
)


async def run():

    engine = StrategyPriorityEngine()

    result = await engine.prioritize(
        {
            "score": 95.0,
            "horizon": "long_term",
        },
        {
            "score": 95.45,
            "priority": "high",
        },
        {
            "score": 7.53,
            "level": "low",
        },
    )

    print(result)

    assert result["status"] == (
        "strategy_priority_calculated"
    )

    priority = result["priority"]

    assert priority["score"] == 94.65

    assert priority["level"] == (
        "critical"
    )

    assert priority["action"] == (
        "execute_priority_strategy"
    )

    assert priority["optimization_score"] == (
        95.0
    )

    assert priority["opportunity_score"] == (
        95.45
    )

    assert priority["risk_score"] == (
        7.53
    )

    print(
        "PASS | Strategy Priority Engine"
    )


asyncio.run(run())
