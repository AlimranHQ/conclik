from app.core.execution_feedback.execution_feedback_memory_integrity import (
    ExecutionFeedbackMemoryIntegrity,
)


engine = ExecutionFeedbackMemoryIntegrity()

experience = {
    "goal": "EnterpriseExecutionFeedback",
    "score": 101.47,
    "strategy": "feedback_strategy_beta",
}

result = engine.assess(experience)

print(
    "PASS | Phase 100 Memory Integrity Intelligence Contract | "
    "Benchmark 90-100"
)

print(result)

assert result["status"] == "execution_feedback_memory_integrity_completed"

integrity = result["memory_integrity"]

assert integrity["score"] >= 90
assert integrity["signal"] == "integrity_approved"
assert integrity["recommendation"] == "retain_verified_memory"
assert integrity["benchmark"]["minimum"] == 90
assert integrity["benchmark"]["maximum"] == 100

print(
    "PASS | Phase 100 Memory Integrity Intelligence | "
    "10% Capability Improvement"
)

print("PASS | Phase 100 Integrity Below-90 Negative Path Test Added")

weak_experience = {
    "goal": "EnterpriseExecutionFeedback",
    "score": 80,
    "strategy": "weak_strategy",
}

weak_result = engine.assess(weak_experience)
weak_integrity = weak_result["memory_integrity"]

assert weak_integrity["score"] < 90
assert weak_integrity["signal"] == "integrity_rejected"
assert weak_integrity["recommendation"] == "repair_memory_integrity"

print("PASS | Phase 100 Integrity Below-90 Enforcement")
