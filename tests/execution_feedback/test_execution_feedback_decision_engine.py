import asyncio

from app.core.execution_feedback.execution_feedback_decision_engine import (
    ExecutionFeedbackDecisionEngine,
)


async def run():

    engine = ExecutionFeedbackDecisionEngine()

    result = await engine.decide(
        {
            "feedback_score": 94.89,
            "pattern_score": 94.89,
            "strategy_score": 96.89,
            "selected_strategy": "feedback_strategy_beta",
            "priority": "low",
        }
    )

    print(result)

    assert result["status"] == (
        "execution_feedback_decision_ready"
    )

    decision = result["decision"]

    assert decision["score"] == 95.56

    assert decision["action"] == (
        "deploy_feedback_strategy"
    )

    assert decision["status"] == (
        "feedback_strategy_authorized"
    )

    assert decision["priority"] == "low"

    assert decision["feedback_score"] == 94.89
    assert decision["pattern_score"] == 94.89
    assert decision["strategy_score"] == 96.89

    assert decision["selected_strategy"] == (
        "feedback_strategy_beta"
    )

    print(
        "PASS | Execution Feedback Decision Engine"
    )


asyncio.run(run())
