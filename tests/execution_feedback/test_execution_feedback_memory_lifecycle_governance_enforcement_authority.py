from app.core.execution_feedback.execution_feedback_memory_lifecycle_governance_enforcement_authority import run


approved = run()

assert approved["status"] == "execution_feedback_memory_lifecycle_governance_enforcement_authority_completed"
assert approved["memory_lifecycle_governance_enforcement_authority"]["score"] == 100.0
assert approved["memory_lifecycle_governance_enforcement_authority"]["signal"] == "governance_enforcement_authorized"
assert approved["memory_lifecycle_governance_enforcement_authority"]["action"] == "authorize_memory_lifecycle_enforcement"
assert approved["memory_lifecycle_governance_enforcement_authority"]["benchmark"]["minimum"] == 90
assert approved["memory_lifecycle_governance_enforcement_authority"]["benchmark"]["maximum"] == 100

print("PASS | Phase 111 Governance Enforcement Authority Contract | Benchmark 90-100")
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
    )
}

rejected_components["enforcement_supervision"] = 89

rejected = run(rejected_components)

assert rejected["memory_lifecycle_governance_enforcement_authority"]["score"] == 89.0
assert rejected["memory_lifecycle_governance_enforcement_authority"]["score"] < 90
assert rejected["memory_lifecycle_governance_enforcement_authority"]["signal"] == "governance_enforcement_authorization_rejected"
assert rejected["memory_lifecycle_governance_enforcement_authority"]["action"] == "repair_memory"

print("PASS | Phase 111 Governance Enforcement Authority Below-90 Negative Path | Benchmark 90-100")
print(rejected)

print("PASS | Phase 111 Enterprise Memory Lifecycle Governance Enforcement Authority")
