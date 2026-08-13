from app.core.execution_feedback.execution_feedback_memory_certification import (
    ExecutionFeedbackMemoryCertification,
)


engine = ExecutionFeedbackMemoryCertification()

memory = {
    "goal": "EnterpriseExecutionFeedback",
    "score": 101.47,
    "strategy": "feedback_strategy_beta",
    "governance": {"score": 100, "signal": "governance_approved"},
    "audit": {"score": 100, "signal": "audit_approved"},
    "integrity": {"score": 100, "signal": "integrity_approved"},
    "verification": {"score": 100, "signal": "verification_approved"},
    "validation": {"score": 100, "signal": "validation_approved"},
}

result = engine.certify(memory)
certification = result["memory_certification"]

assert result["status"] == "execution_feedback_memory_certification_completed"
assert certification["score"] == 100
assert certification["signal"] == "certification_approved"
assert certification["recommendation"] == "certify_and_retain_memory"
assert certification["benchmark"]["minimum"] == 90
assert certification["benchmark"]["maximum"] == 100

print(
    "PASS | Phase 103 Memory Certification Intelligence Contract | "
    "Benchmark 90-100"
)
print(result)

negative_memory = dict(memory)
negative_memory["governance"] = {
    "score": 89,
    "signal": "governance_review_required",
}

negative_result = engine.certify(negative_memory)
negative_certification = negative_result["memory_certification"]

assert negative_certification["score"] < 90
assert negative_certification["signal"] == "certification_rejected"
assert (
    negative_certification["recommendation"]
    == "repair_memory_before_certification"
)

print(
    "PASS | Phase 103 Certification Below-90 Negative Path | "
    "Benchmark 90-100"
)
print(negative_result)
