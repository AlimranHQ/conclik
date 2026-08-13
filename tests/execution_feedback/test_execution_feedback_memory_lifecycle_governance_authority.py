from app.core.execution_feedback.execution_feedback_memory_lifecycle_governance_authority import (
    ExecutionFeedbackMemoryLifecycleGovernanceAuthority,
)


authority = ExecutionFeedbackMemoryLifecycleGovernanceAuthority()

approved = authority.govern({
    "memory_lifecycle_supervision": {
        "score": 100,
        "components": {
            "governance": 100,
            "audit": 100,
            "integrity": 100,
            "verification": 100,
            "validation": 100,
            "certification": 100,
            "lifecycle": 100,
            "orchestration": 100,
            "controller": 100,
            "supervision": 100,
        }
    }
})

print(
    "PASS | Phase 108 Governance Authority Contract | Benchmark 90-100"
)
print(approved)

assert approved["memory_lifecycle_governance_authority"]["score"] == 100
assert approved["memory_lifecycle_governance_authority"]["signal"] == "governance_authorized"
assert approved["memory_lifecycle_governance_authority"]["action"] == "authorize_memory_lifecycle"

rejected = authority.govern({
    "memory_lifecycle_supervision": {
        "score": 89,
        "components": {
            "governance": 89,
            "audit": 100,
            "integrity": 100,
            "verification": 100,
            "validation": 100,
            "certification": 100,
            "lifecycle": 100,
            "orchestration": 100,
            "controller": 100,
            "supervision": 100,
        }
    }
})

print(
    "PASS | Phase 108 Governance Authority Below-90 Negative Path | Benchmark 90-100"
)
print(rejected)

assert rejected["memory_lifecycle_governance_authority"]["score"] < 90
assert rejected["memory_lifecycle_governance_authority"]["signal"] == "governance_rejected"
assert rejected["memory_lifecycle_governance_authority"]["action"] == "repair_memory"

print("PASS | Phase 108 Enterprise Memory Lifecycle Governance Authority")
