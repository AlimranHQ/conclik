from app.core.execution_feedback.execution_feedback_memory_validation import (
    ExecutionFeedbackMemoryValidation,
)

experience = {
    "goal": "EnterpriseExecutionFeedback",
    "score": 101.47,
    "strategy": "feedback_strategy_beta",
}

result = ExecutionFeedbackMemoryValidation().validate(experience)

assert result["status"] == "execution_feedback_memory_validation_completed"

validation = result["memory_validation"]

assert validation["score"] >= 90
assert validation["signal"] == "validation_approved"
assert validation["recommendation"] == "retain_validated_memory"

assert validation["benchmark"]["minimum"] == 90
assert validation["benchmark"]["maximum"] == 100

assert validation["governance"]["score"] >= 90
assert validation["audit"]["score"] >= 90
assert validation["integrity"]["score"] >= 90

print("PASS | Phase 102 Memory Validation Intelligence Contract | Benchmark 90-100")
print(result)

# Phase 102 Negative Path: Below-90 Validation Enforcement
class BelowBenchmarkValidation(ExecutionFeedbackMemoryValidation):

    def _score_governance(self, experience):
        return 89


negative = BelowBenchmarkValidation().validate(experience)

negative_validation = negative["memory_validation"]

assert negative_validation["score"] < 90
assert negative_validation["signal"] == "validation_rejected"
assert negative_validation["recommendation"] == "repair_memory_before_validation"
assert negative_validation["governance"]["score"] == 89
assert negative_validation["governance"]["signal"] == "governance_review_required"

print("PASS | Phase 102 Validation Below-90 Negative Path | Benchmark 90-100")
print(negative)
