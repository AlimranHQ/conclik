import asyncio

from app.core.execution_feedback.feedback_learning_engine import (
    FeedbackLearningEngine,
)


async def run():

    engine = FeedbackLearningEngine()

    result = await engine.learn(
        {
            "score": 94.89,
        },
        {
            "previous_score": 90.0,
        },
    )

    print(result)

    assert result["status"] == (
        "feedback_learning_completed"
    )

    learning = result["learning"]

    assert learning["score"] == 95.67
    assert learning["signal"] == (
        "strong_learning"
    )
    assert learning["action"] == (
        "reinforce_learning"
    )
    assert learning["improvement"] == 4.89

    print(
        "PASS | Feedback Learning Engine"
    )


asyncio.run(run())
