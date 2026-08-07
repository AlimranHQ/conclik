import asyncio

from app.core.cognitive_optimization.decision_policy_optimizer import (
    DecisionPolicyOptimizer,
)


async def run():

    optimizer = DecisionPolicyOptimizer()

    result = await optimizer.optimize(
        recommendation="optimize_incrementally",
        confidence={
            "value": 0.959,
            "level": "very_high",
        },
        selected_strategy={
            "name": "strategy_beta",
            "score": 96,
        },
    )

    print(result)

    assert result["status"] == "policy_optimized"

    policy = result["policy"]

    assert policy["mode"] == "aggressive_optimization"
    assert policy["priority"] == "high"
    assert policy["recommendation"] == "optimize_incrementally"
    assert policy["strategy"]["name"] == "strategy_beta"
    assert policy["confidence"] == 0.959

    print("PASS | Decision Policy Optimizer")


asyncio.run(run())
