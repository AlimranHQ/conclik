from app.core.execution_feedback.execution_feedback_memory_lifecycle_governance_enforcement_authority_enforcement_supervisor_authority import run


approved = run()

assert approved["status"] == "execution_feedback_memory_lifecycle_governance_enforcement_authority_enforcement_supervisor_authority_completed"
assert approved["memory_lifecycle_governance_enforcement_authority_enforcement_supervisor_authority"]["score"] == 100.0
assert approved["memory_lifecycle_governance_enforcement_authority_enforcement_supervisor_authority"]["signal"] == "governance_enforcement_supervisor_authorized"
assert approved["memory_lifecycle_governance_enforcement_authority_enforcement_supervisor_authority"]["action"] == "authorize_memory_lifecycle_governance_enforcement"
assert approved["memory_lifecycle_governance_enforcement_authority_enforcement_supervisor_authority"]["benchmark"]["minimum"] == 90
assert approved["memory_lifecycle_governance_enforcement_authority_enforcement_supervisor_authority"]["benchmark"]["maximum"] == 100

print("PASS | Phase 115 Supervisor Authority Contract | Benchmark 90-100")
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
        "authority_enforcement",
        "enforcement_supervisor",
    )
}

rejected_components["enforcement_supervisor"] = 89

rejected = run(rejected_components)

assert rejected["memory_lifecycle_governance_enforcement_authority_enforcement_supervisor_authority"]["score"] == 89.0
assert rejected["memory_lifecycle_governance_enforcement_authority_enforcement_supervisor_authority"]["score"] < 90
assert rejected["memory_lifecycle_governance_enforcement_authority_enforcement_supervisor_authority"]["signal"] == "governance_enforcement_supervisor_authorization_rejected"
assert rejected["memory_lifecycle_governance_enforcement_authority_enforcement_supervisor_authority"]["action"] == "repair_memory"

print("PASS | Phase 115 Supervisor Authority Below-90 Negative Path | Benchmark 90-100")
print(rejected)

print("PASS | Phase 115 Enterprise Memory Lifecycle Governance Enforcement Authority Enforcement Supervisor Authority")
