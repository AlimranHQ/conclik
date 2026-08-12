from app.core.execution_feedback.execution_feedback_memory_consolidation import (
    ExecutionFeedbackMemoryConsolidation,
)


def main():
    engine = ExecutionFeedbackMemoryConsolidation()

    result = engine.consolidate(
        {
            "score": 102.2,
            "signal": "strong_memory",
            "recommendation": "reuse_successful_experience",
            "experience": {
                "goal": "EnterpriseExecutionFeedback",
                "score": 101.47,
                "strategy": "feedback_strategy_beta",
                "runtime_score": 101.47,
                "integration_score": 102.94,
            },
        },
        {
            "score": 101.47,
            "signal": "strong_memory",
            "recommendation": "reuse_successful_experience",
            "experience": {
                "goal": "EnterpriseExecutionFeedback",
                "score": 101.47,
                "strategy": "feedback_strategy_beta",
            },
            "count": 1,
        },
    )

    print(result)

    assert result["status"] == (
        "execution_feedback_memory_consolidation_completed"
    )

    consolidation = result["memory_consolidation"]

    assert consolidation["score"] >= 90
    assert consolidation["signal"] == "strong_consolidation"
    assert consolidation["recommendation"] == (
        "retain_and_reuse_experience"
    )

    record = consolidation["record"]

    assert record.goal == "EnterpriseExecutionFeedback"
    assert record.learning["strategy"] == "feedback_strategy_beta"
    assert record.adaptive["runtime_score"] >= 90
    assert record.adaptive["integration_score"] >= 90

    print(
        "PASS | Phase 97 Memory Consolidation | Benchmark 90+"
    )


if __name__ == "__main__":
    main()
