from app.core.execution_feedback.execution_feedback_memory_lifecycle_governance_enforcement_authority_supervisor import run


approved = run()

assert approved["status"] == "execution_feedback_memory_lifecycle_governance_enforcement_authority_supervisor_completed"
assert approved["memory_lifecycle_governance_enforcement_authority_supervision"]["score"] == 100.0
assert approved["memory_lifecycle_governance_enforcement_authority_supervision"]["signal"] == "governance_enforcement_authority_supervised"
assert approved["memory_lifecycle_governance_enforcement_authority_supervision"]["action"] == "continue_memory_lifecycle_enforcement"
assert approved["memory_lifecycle_governance_enforcement_authority_supervision"]["benchmark"]["minimum"] == 90
assert approved["memory_lifecycle_governance_enforcement_authority_supervision"]["benchmark"]["maximum"] == 100

print("PASS | Phase 112 Authority Supervisor Contract | Benchmark 90-100")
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
    )
}

rejected_components["enforcement_authority"] = 89

rejected = run(rejected_components)

assert rejected["memory_lifecycle_governance_enforcement_authority_supervision"]["score"] == 89.0
assert rejected["memory_lifecycle_governance_enforcement_authority_supervision"]["score"] < 90
assert rejected["memory_lifecycle_governance_enforcement_authority_supervision"]["signal"] == "governance_enforcement_authority_supervision_rejected"
assert rejected["memory_lifecycle_governance_enforcement_authority_supervision"]["action"] == "repair_memory"

print("PASS | Phase 112 Authority Supervisor Below-90 Negative Path | Benchmark 90-100")
print(rejected)

print("PASS | Phase 112 Enterprise Memory Lifecycle Governance Enforcement Authority Supervisor")
