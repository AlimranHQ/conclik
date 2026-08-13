from app.core.execution_feedback.execution_feedback_memory_lifecycle_governance_enforcement_supervisor import run


approved = run()

assert approved["status"] == "execution_feedback_memory_lifecycle_governance_enforcement_supervisor_completed"
assert approved["memory_lifecycle_governance_enforcement_supervision"]["score"] == 100.0
assert approved["memory_lifecycle_governance_enforcement_supervision"]["signal"] == "governance_enforcement_supervised"
assert approved["memory_lifecycle_governance_enforcement_supervision"]["action"] == "continue_memory_lifecycle_enforcement"
assert approved["memory_lifecycle_governance_enforcement_supervision"]["benchmark"]["minimum"] == 90
assert approved["memory_lifecycle_governance_enforcement_supervision"]["benchmark"]["maximum"] == 100

print("PASS | Phase 110 Governance Enforcement Supervisor Contract | Benchmark 90-100")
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
    )
}

rejected_components["enforcement"] = 89

rejected = run(rejected_components)

assert rejected["memory_lifecycle_governance_enforcement_supervision"]["score"] == 89.0
assert rejected["memory_lifecycle_governance_enforcement_supervision"]["score"] < 90
assert rejected["memory_lifecycle_governance_enforcement_supervision"]["signal"] == "governance_enforcement_supervision_rejected"
assert rejected["memory_lifecycle_governance_enforcement_supervision"]["action"] == "repair_memory"

print("PASS | Phase 110 Governance Enforcement Supervisor Below-90 Negative Path | Benchmark 90-100")
print(rejected)

print("PASS | Phase 110 Enterprise Memory Lifecycle Governance Enforcement Supervisor")
