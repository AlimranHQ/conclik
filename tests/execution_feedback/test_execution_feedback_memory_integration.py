import asyncio

from app.core.execution_feedback.execution_feedback_memory_integration import (
    ExecutionFeedbackMemoryIntegration,
)


async def main():
    engine = ExecutionFeedbackMemoryIntegration()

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
        "execution_feedback_memory_integration_completed"
    )

    memory = result["memory_integration"]

    assert memory["score"] >= 90
    assert memory["signal"] == "strong_memory"
    assert memory["recommendation"] == (
        "reuse_successful_experience"
    )

    experience = memory["experience"]

    assert experience["goal"] == "EnterpriseExecutionFeedback"
    assert experience["score"] == 101.47
    assert experience["strategy"] == "feedback_strategy_beta"
    assert experience["integration_score"] == 102.94

    persistent = memory["persistent_memory"]

    assert persistent["status"] == "persistent_memory_updated"
    assert persistent["memory"]["stored"] is True

    bus = memory["memory_bus"]

    assert bus["status"] == "memory_event_published"
    assert bus["event"]["stored"] is True

    print(
        "PASS | Phase 96 Execution Feedback → Persistent Memory → Memory Bus | Benchmark 90+"
    )


if __name__ == "__main__":
    asyncio.run(main())
