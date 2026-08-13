from app.core.execution_feedback.execution_feedback_memory_governance import (
    ExecutionFeedbackMemoryGovernance,
)


engine = ExecutionFeedbackMemoryGovernance()


high = engine.govern({
    "goal": "EnterpriseExecutionFeedback",
    "score": 101.47,
    "strategy": "feedback_strategy_beta",
})

assert high["memory_governance"]["score"] == 100
assert high["memory_governance"]["signal"] == "governance_approved"
assert high["memory_governance"]["recommendation"] == "retain_memory"


valid = engine.govern({
    "goal": "EnterpriseExecutionFeedback",
    "score": 95,
    "strategy": "feedback_strategy_beta",
})

assert valid["memory_governance"]["score"] == 95
assert valid["memory_governance"]["signal"] == "governance_approved"
assert valid["memory_governance"]["recommendation"] == "retain_memory"


low = engine.govern({
    "goal": "EnterpriseExecutionFeedback",
    "score": 80,
    "strategy": "feedback_strategy_alpha",
})

assert low["memory_governance"]["score"] == 80
assert low["memory_governance"]["signal"] == "governance_review_required"
assert low["memory_governance"]["recommendation"] == "review_memory"


print("PASS | Phase 98 Memory Governance Contract | Benchmark 90-100")
print(engine.govern({
    "goal": "EnterpriseExecutionFeedback",
    "score": 101.47,
    "strategy": "feedback_strategy_beta",
}))
