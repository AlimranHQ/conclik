import asyncio

from app.core.execution_feedback.execution_feedback_orchestrator import (
    ExecutionFeedbackOrchestrator,
)


async def run():

    orchestrator = ExecutionFeedbackOrchestrator()

    context = {
        "feedback": {
            "score": 94.89,
        },
        "outcome": {
            "score": 96.0,
        },
        "patterns": {},
    }

    result = await orchestrator.run(context)

    print(result)

    assert result["status"] == (
        "execution_feedback_completed"
    )

    feedback = result["feedback"]
    patterns = result["patterns"]
    strategy = result["strategy"]
    decision = result["decision"]

    assert feedback["score"] == 95.44
    assert feedback["signal"] == "very_strong_positive"
    assert feedback["recommendation"] == "reinforce_strategy"

    assert patterns["pattern_score"] == 95.44
    assert patterns["priority"] == "low"
    assert patterns["pattern_count"] >= 1

    assert strategy["selected_strategy"]["name"] == (
        "feedback_strategy_beta"
    )

    assert strategy["selected_strategy"]["feedback_score"] == (
        97.44
    )

    assert decision["score"] >= 90
    assert decision["action"] == (
        "deploy_feedback_strategy"
    )
    assert decision["status"] == (
        "feedback_strategy_authorized"
    )
    assert decision["priority"] == "low"

    print("Feedback Score:", feedback["score"])
    print("Pattern Score:", patterns["pattern_score"])
    print(
        "Strategy Score:",
        strategy["selected_strategy"]["feedback_score"],
    )
    print("Decision Score:", decision["score"])
    print("PASS MARK: 90+")
    print("PASS | Enterprise Execution Feedback Orchestrator")


if __name__ == "__main__":
    asyncio.run(run())
