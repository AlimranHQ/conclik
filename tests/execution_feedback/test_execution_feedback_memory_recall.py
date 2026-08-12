import asyncio

from app.core.execution_feedback.execution_feedback_memory_recall import (
    ExecutionFeedbackMemoryRecall,
)


async def main():
    engine = ExecutionFeedbackMemoryRecall()

    stored = engine.memory.remember(
        "EnterpriseExecutionFeedback",
        101.47,
        "feedback_strategy_beta",
    )

    assert stored["status"] == "persistent_memory_updated"

    result = await engine.run(
        "EnterpriseExecutionFeedback"
    )

    print(result)

    assert result["status"] == (
        "execution_feedback_memory_recall_completed"
    )

    recall = result["memory_recall"]

    assert recall["score"] >= 90
    assert recall["signal"] == "strong_memory"
    assert recall["recommendation"] == (
        "reuse_successful_experience"
    )

    assert recall["experience"]["goal"] == (
        "EnterpriseExecutionFeedback"
    )

    assert recall["experience"]["strategy"] == (
        "feedback_strategy_beta"
    )

    assert recall["experience"]["stored"] is True
    assert recall["count"] == 1

    print(
        "PASS | Phase 96 Experience Recall Integration | Benchmark 90+"
    )


if __name__ == "__main__":
    asyncio.run(main())
