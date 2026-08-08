import asyncio

from app.core.adaptive_intelligence.adaptive_decision_controller import (
    AdaptiveDecisionController,
)


async def run():

    controller = AdaptiveDecisionController()

    result = await controller.decide(
        {
            "score": 95,
            "mode": "continuous_adaptation",
        },
        {
            "name": "strategy_beta",
            "evolved_score": 100,
        },
        {
            "score": 96.1,
            "signal": "strong_positive",
            "action": "reinforce_strategy",
        },
    )

    print(result)

    assert result["status"] == (
        "adaptive_decision_ready"
    )

    decision = result["decision"]

    assert decision["score"] == 97.08
    assert decision["action"] == (
        "apply_adaptive_strategy"
    )
    assert decision["priority"] == "high"

    assert decision["feedback_action"] == (
        "reinforce_strategy"
    )

    assert decision["strategy"]["name"] == (
        "strategy_beta"
    )

    print("PASS | Adaptive Decision Controller")


asyncio.run(run())
