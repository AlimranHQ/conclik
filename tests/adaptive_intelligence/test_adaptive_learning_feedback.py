import asyncio

from app.core.adaptive_intelligence.adaptive_learning_feedback import (
    AdaptiveLearningFeedback,
)


async def run():

    engine = AdaptiveLearningFeedback()

    result = await engine.generate(
        {
            "score": 94,
        },
        {
            "score": 95,
            "mode": "continuous_adaptation",
        },
        {
            "name": "strategy_beta",
            "evolved_score": 100,
        },
    )

    print(result)

    assert result["status"] == (
        "learning_feedback_generated"
    )

    feedback = result["feedback"]

    assert feedback["score"] == 96.1
    assert feedback["signal"] == "strong_positive"
    assert feedback["action"] == "reinforce_strategy"

    assert feedback["sources"]["learning"] == 94
    assert feedback["sources"]["adaptation"] == 95
    assert feedback["sources"]["strategy"] == 100

    print("PASS | Adaptive Learning Feedback")


asyncio.run(run())
