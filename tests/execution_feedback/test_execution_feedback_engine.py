import asyncio

from app.core.execution_feedback.execution_feedback_engine import (
    ExecutionFeedbackEngine,
)


async def run():

    engine = ExecutionFeedbackEngine()

    result = await engine.analyze(
        {
            "score": 93.78,
        },
        {
            "score": 96.0,
        },
    )

    print(result)

    assert result["status"] == (
        "execution_feedback_analyzed"
    )

    feedback = result["feedback"]

    assert feedback["score"] == 94.89

    assert feedback["signal"] == (
        "strong_positive"
    )

    assert feedback["recommendation"] == (
        "reinforce_strategy"
    )

    print(
        "PASS | Execution Feedback Engine"
    )


asyncio.run(run())
