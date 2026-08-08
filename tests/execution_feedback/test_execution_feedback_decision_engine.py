import asyncio

from app.core.execution_feedback.execution_feedback_decision_engine import (
    ExecutionFeedbackDecisionEngine,
)


async def run():

    engine = ExecutionFeedbackDecisionEngine()

    result = await engine.decide(
        {
            "score": 94.89,
        },
        {
            "score": 95.67,
        },
        {
            "score": 95.32,
            "selected_strategy": {
                "name": "strategy_beta",
                "optimized_score": 98.68,
            },
        },
    )

    print(result)

    assert result["status"] == (
        "execution_feedback_decision_ready"
    )

    decision = result["decision"]

    assert decision["score"] == 95.30

    assert decision["action"] == (
        "reinforce_execution_strategy"
    )

    assert decision["priority"] == "high"

    assert decision["strategy"]["name"] == (
        "strategy_beta"
    )

    print(
        "PASS | Execution Feedback Decision Engine"
    )


asyncio.run(run())
