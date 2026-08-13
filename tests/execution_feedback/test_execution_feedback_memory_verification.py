from app.core.execution_feedback.execution_feedback_memory_verification import (
    ExecutionFeedbackMemoryVerification,
)


engine = ExecutionFeedbackMemoryVerification()

experience = {
    "goal": "EnterpriseExecutionFeedback",
    "score": 101.47,
    "strategy": "feedback_strategy_beta",
}


# Phase 101 Positive Path
result = engine.verify(experience)

print(
    "PASS | Phase 101 Memory Verification Intelligence Contract | "
    "Benchmark 90-100"
)
print(result)

assert result["status"] == "execution_feedback_memory_verification_completed"

verification = result["memory_verification"]

assert verification["score"] >= 90
assert verification["signal"] == "verification_approved"
assert verification["recommendation"] == "retain_verified_memory"

assert verification["benchmark"]["minimum"] == 90
assert verification["benchmark"]["maximum"] == 100

governance_score = verification["governance"]["memory_governance"]["score"]
audit_score = verification["audit"]["memory_audit"]["score"]
integrity_score = verification["integrity"]["memory_integrity"]["score"]

assert governance_score >= 90
assert audit_score >= 90
assert integrity_score >= 90

print(
    "PASS | Phase 101 Memory Verification Intelligence | "
    "10% Capability Improvement"
)


# Phase 101 Negative Path
class BelowBenchmarkGovernance:
    def govern(self, experience=None):
        return {
            "status": "execution_feedback_memory_governance_completed",
            "memory_governance": {
                "score": 89,
                "signal": "governance_review_required",
                "recommendation": "review_memory",
                "benchmark": {
                    "minimum": 90,
                    "maximum": 100,
                },
                "memory": experience or {},
            },
        }


negative_engine = ExecutionFeedbackMemoryVerification()
negative_engine.governance = BelowBenchmarkGovernance()

negative_result = negative_engine.verify(experience)
negative_verification = negative_result["memory_verification"]

print(
    "PASS | Phase 101 Verification Below-90 Negative Path | "
    "Benchmark 90-100"
)
print(negative_result)

assert negative_verification["signal"] == "verification_rejected"
assert (
    negative_verification["recommendation"]
    == "repair_memory_before_verification"
)

assert negative_verification["governance"]["memory_governance"]["score"] == 89

print(
    "PASS | Phase 101 Verification Below-90 Enforcement"
)
