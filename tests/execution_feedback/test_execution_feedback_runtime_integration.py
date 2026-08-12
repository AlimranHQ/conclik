import asyncio

from app.core.execution_feedback.execution_feedback_runtime_integration import (
    ExecutionFeedbackRuntimeIntegration,
)


async def main():
    engine = ExecutionFeedbackRuntimeIntegration()

    result = await engine.run(
        {
            "score": 95,
            "signal": "strong_positive",
            "recommendation": "reinforce_strategy",
        },
        runtime_result={
            "status": "runtime_execution_completed",
            "success": True,
            "score": 100,
        },
        reflection={"score": 95},
        meta_reasoning={"score": 95},
        strategies=[
            {"name": "feedback_strategy_alpha", "score": 92},
            {"name": "feedback_strategy_beta", "score": 95},
            {"name": "feedback_strategy_gamma", "score": 90},
        ],
    )

    print(result)

    assert result["status"] == (
        "execution_feedback_runtime_integration_completed"
    )

    integration = result["runtime_integration"]

    assert integration["score"] >= 90
    assert integration["signal"] == "strong_positive"
    assert integration["recommendation"] == (
        "reinforce_runtime_strategy"
    )

    adaptive = integration["adaptive_intelligence"]["integration"]

    assert adaptive["score"] >= 90

    adaptive_intelligence = adaptive["adaptive_intelligence"]

    assert adaptive_intelligence["status"] == (
        "adaptive_intelligence_completed"
    )

    assert (
        adaptive_intelligence["decision"]["decision"]["score"]
        >= 90
    )

    runtime = integration["runtime_intelligence"]

    assert runtime["status"] == "intelligence_completed"

    assert runtime["feedback"]["status"] == "feedback_completed"
    assert runtime["intelligence"]["status"] == "intelligence_ready"
    assert runtime["adaptive"]["status"] == "adaptive_connected"

    print(
        "PASS | Phase 95 Execution Feedback → Adaptive → Runtime Integration | Benchmark 90+"
    )


if __name__ == "__main__":
    asyncio.run(main())
