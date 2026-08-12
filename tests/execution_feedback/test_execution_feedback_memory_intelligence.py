import asyncio

from app.core.execution_feedback.execution_feedback_memory_intelligence import (
    ExecutionFeedbackMemoryIntelligence,
)


async def main():
    engine = ExecutionFeedbackMemoryIntelligence()

    result = await engine.run(
        {
            "status": "execution_feedback_runtime_integration_completed",
            "runtime_integration": {
                "score": 101.47,
                "signal": "strong_positive",
                "recommendation": "reinforce_runtime_strategy",
                "adaptive_intelligence": {
                    "integration": {
                        "score": 102.94,
                        "adaptive_intelligence": {
                            "status": "adaptive_intelligence_completed",
                            "decision": {
                                "decision": {
                                    "score": 101.62,
                                    "action": "apply_adaptive_strategy",
                                    "strategy": {
                                        "name": "feedback_strategy_beta",
                                    },
                                }
                            },
                        },
                    }
                },
            },
        },
        goal="EnterpriseExecutionFeedback",
    )

    print(result)

    assert result["status"] == (
        "execution_feedback_memory_intelligence_completed"
    )

    intelligence = result["memory_intelligence"]

    assert intelligence["score"] >= 90
    assert intelligence["signal"] == (
        "strong_memory_intelligence"
    )
    assert intelligence["recommendation"] == (
        "reuse_successful_experience"
    )

    store = intelligence["memory_store"]["memory_integration"]

    assert store["score"] >= 90
    assert store["persistent_memory"]["status"] == (
        "persistent_memory_updated"
    )
    assert store["memory_bus"]["status"] == (
        "memory_event_published"
    )

    recall = intelligence["memory_recall"]["memory_recall"]

    assert recall["score"] >= 90
    assert recall["signal"] == "strong_memory"
    assert recall["recommendation"] == (
        "reuse_successful_experience"
    )
    assert recall["experience"]["strategy"] == (
        "feedback_strategy_beta"
    )

    print(
        "PASS | Phase 96 Unified Memory Intelligence | Benchmark 90+"
    )


if __name__ == "__main__":
    asyncio.run(main())
