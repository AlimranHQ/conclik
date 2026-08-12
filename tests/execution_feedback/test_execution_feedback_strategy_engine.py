import asyncio

from app.core.execution_feedback.execution_feedback_strategy_engine import (
    ExecutionFeedbackStrategyEngine,
)


async def run():

    engine = ExecutionFeedbackStrategyEngine()

    result = await engine.select(
        {
            "pattern_score": 94.89,
            "patterns": [
                "strong_positive_feedback_pattern",
                "strategy_reinforcement_pattern",
            ],
            "pattern_count": 2,
            "priority": "low",
            "recommendation": "retain_positive_feedback_patterns",
        }
    )

    print(result)

    assert result["status"] == (
        "execution_feedback_strategy_selected"
    )

    strategy = result["strategy"]

    assert strategy["selected_strategy"]["name"] == (
        "feedback_strategy_beta"
    )

    assert strategy["selected_strategy"]["base_score"] == 94.0

    assert strategy["selected_strategy"]["feedback_score"] == 96.89

    assert strategy["strategy_count"] == 3

    assert strategy["pattern_score"] == 94.89

    assert strategy["priority"] == "low"

    assert strategy["mode"] == (
        "continuous_feedback_optimization"
    )

    assert strategy["recommendation"] == (
        "deploy_selected_feedback_strategy"
    )

    print(
        "PASS | Execution Feedback Strategy Engine"
    )


asyncio.run(run())
