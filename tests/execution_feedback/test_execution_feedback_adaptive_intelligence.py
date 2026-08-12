import asyncio

from app.core.execution_feedback.execution_feedback_adaptive_intelligence import (
    ExecutionFeedbackAdaptiveIntelligence,
)


async def main():
    engine = ExecutionFeedbackAdaptiveIntelligence()

    result = await engine.run(
        {
            "score": 95,
            "signal": "strong_positive",
            "recommendation": "reinforce_strategy",
        }
    )

    print(result)

    assert result["status"] == (
        "execution_feedback_adaptive_intelligence_completed"
    )

    integration = result["integration"]

    assert integration["score"] >= 90
    assert integration["signal"] == "strong_positive"
    assert integration["recommendation"] == "reinforce_adaptive_strategy"

    adaptive_learning = integration["adaptive_learning"]["adaptive_learning"]

    assert adaptive_learning["score"] >= 90
    assert adaptive_learning["learning"]["score"] >= 90
    assert adaptive_learning["optimization"]["score"] >= 90
    assert adaptive_learning["adaptive"]["score"] >= 90

    adaptive_intelligence = integration["adaptive_intelligence"]

    assert adaptive_intelligence["status"] == (
        "adaptive_intelligence_completed"
    )

    assert (
        adaptive_intelligence["adaptation"]["adaptation"]["score"]
        >= 90
    )

    assert (
        adaptive_intelligence["strategy"]["selected_strategy"]["evolved_score"]
        >= 90
    )

    assert (
        adaptive_intelligence["feedback"]["feedback"]["score"]
        >= 90
    )

    assert (
        adaptive_intelligence["decision"]["decision"]["score"]
        >= 90
    )

    print(
        "PASS | Phase 95 Unified Execution Feedback → Adaptive Intelligence | Benchmark 90+"
    )


if __name__ == "__main__":
    asyncio.run(main())
