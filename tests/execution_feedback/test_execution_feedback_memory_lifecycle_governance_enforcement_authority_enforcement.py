from app.core.execution_feedback.execution_feedback_memory_lifecycle_governance_enforcement_authority_enforcement import run


approved = run()

assert approved["status"] == "execution_feedback_memory_lifecycle_governance_enforcement_authority_enforcement_completed"
assert approved["memory_lifecycle_governance_enforcement_authority_enforcement"]["score"] == 100.0
assert approved["memory_lifecycle_governance_enforcement_authority_enforcement"]["signal"] == "governance_enforcement_authority_enforced"
assert approved["memory_lifecycle_governance_enforcement_authority_enforcement"]["action"] == "enforce_memory_lifecycle_governance"
assert approved["memory_lifecycle_governance_enforcement_authority_enforcement"]["benchmark"]["minimum"] == 90
assert approved["memory_lifecycle_governance_enforcement_authority_enforcement"]["benchmark"]["maximum"] == 100

print("PASS | Phase 113 Authority Enforcement Contract | Benchmark 90-100")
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
        "enforcement",
        "enforcement_supervision",
        "enforcement_authority",
        "authority_supervision",
    )
}

rejected_components["authority_supervision"] = 89

rejected = run(rejected_components)

assert rejected["memory_lifecycle_governance_enforcement_authority_enforcement"]["score"] == 89.0
assert rejected["memory_lifecycle_governance_enforcement_authority_enforcement"]["score"] < 90
assert rejected["memory_lifecycle_governance_enforcement_authority_enforcement"]["signal"] == "governance_enforcement_authority_enforcement_rejected"
assert rejected["memory_lifecycle_governance_enforcement_authority_enforcement"]["action"] == "repair_memory"

print("PASS | Phase 113 Authority Enforcement Below-90 Negative Path | Benchmark 90-100")
print(rejected)

print("PASS | Phase 113 Enterprise Memory Lifecycle Governance Enforcement Authority Enforcement")
