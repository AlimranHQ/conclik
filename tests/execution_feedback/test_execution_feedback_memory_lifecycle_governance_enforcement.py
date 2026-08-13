from app.core.execution_feedback.execution_feedback_memory_lifecycle_governance_enforcement import run


approved = run()

assert approved["status"] == "execution_feedback_memory_lifecycle_governance_enforcement_completed"
assert approved["memory_lifecycle_governance_enforcement"]["score"] == 100.0
assert approved["memory_lifecycle_governance_enforcement"]["signal"] == "governance_enforced"
assert approved["memory_lifecycle_governance_enforcement"]["action"] == "enforce_memory_lifecycle"
assert approved["memory_lifecycle_governance_enforcement"]["benchmark"]["minimum"] == 90
assert approved["memory_lifecycle_governance_enforcement"]["benchmark"]["maximum"] == 100

print("PASS | Phase 109 Governance Enforcement Contract | Benchmark 90-100")
print(approved)


rejected_components = {
    component: 100
    for component in (
        "governance",
        "audit",
        "integrity",
        "verification",
        "validation",
        "certification",
        "lifecycle",
        "orchestration",
        "controller",
        "supervision",
        "authority",
    )
}

rejected_components["authority"] = 89

rejected = run(rejected_components)

assert rejected["memory_lifecycle_governance_enforcement"]["score"] == 89.0
assert rejected["memory_lifecycle_governance_enforcement"]["score"] < 90
assert rejected["memory_lifecycle_governance_enforcement"]["signal"] == "governance_enforcement_rejected"
assert rejected["memory_lifecycle_governance_enforcement"]["action"] == "repair_memory"

print("PASS | Phase 109 Governance Enforcement Below-90 Negative Path | Benchmark 90-100")
print(rejected)

print("PASS | Phase 109 Enterprise Memory Lifecycle Governance Enforcement")
