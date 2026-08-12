import asyncio

from app.core.execution_feedback.execution_feedback_adaptive_learning import (
    ExecutionFeedbackAdaptiveLearning,
)


async def main():
    engine = ExecutionFeedbackAdaptiveLearning()

    result = await engine.run({
        "score": 95,
        "signal": "strong_positive",
        "recommendation": "reinforce_strategy",
    })

    print(result)

    assert result["status"] == "execution_feedback_adaptive_learning_completed"

    adaptive_learning = result["adaptive_learning"]

    assert adaptive_learning["score"] >= 90
    assert adaptive_learning["learning"]["score"] >= 90
    assert adaptive_learning["optimization"]["score"] >= 90
    assert adaptive_learning["adaptive"]["score"] >= 90

    print("PASS | Execution Feedback Adaptive Learning | Benchmark 90+")


if __name__ == "__main__":
    asyncio.run(main())
