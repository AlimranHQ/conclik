from app.core.execution_feedback.execution_feedback_memory_audit import (
    ExecutionFeedbackMemoryAudit,
)


def main():
    engine = ExecutionFeedbackMemoryAudit()

    approved = engine.audit(
        {
            "memory_governance": {
                "score": 100,
                "signal": "governance_approved",
                "recommendation": "retain_memory",
            }
        }
    )

    assert approved["memory_audit"]["score"] == 100
    assert approved["memory_audit"]["signal"] == "audit_approved"
    assert approved["memory_audit"]["recommendation"] == "retain_audited_memory"

    review = engine.audit(
        {
            "memory_governance": {
                "score": 89,
                "signal": "governance_review_required",
                "recommendation": "review_memory",
            }
        }
    )

    assert review["memory_audit"]["score"] == 89
    assert review["memory_audit"]["signal"] == "audit_review_required"
    assert review["memory_audit"]["recommendation"] == "review_audited_memory"

    below_benchmark = engine.audit(
        {
            "memory": {
                "goal": "EnterpriseExecutionFeedback",
                "score": 89,
                "strategy": "feedback_strategy_beta",
            }
        }
    )

    assert below_benchmark["memory_audit"]["score"] == 89
    assert below_benchmark["memory_audit"]["signal"] == "audit_review_required"
    assert below_benchmark["memory_audit"]["recommendation"] == "review_audited_memory"

    print("PASS | Phase 99 Memory Audit Contract | Benchmark 90-100")
    print(approved)


if __name__ == "__main__":
    main()
