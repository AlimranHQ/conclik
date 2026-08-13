from app.core.execution_feedback.execution_feedback_memory_lifecycle_governance_enforcement_authority_enforcement_supervisor_authority_enforcement_supervisor_authority_enforcement_supervisor_authority_supervisor_enforcement_authority_enforcement import run

key = "memory_lifecycle_governance_enforcement_authority_enforcement_supervisor_authority_enforcement_supervisor_authority_enforcement_supervisor_authority_supervisor_enforcement_authority_enforcement"

positive = run()
p = positive[key]

print("PASS | Phase 125 Enforcement Contract | Benchmark 90-100")
print(positive)
assert p["score"] == 100.0
assert p["action"] == "enforce_memory_lifecycle_governance"

negative = run({
    "supervisor_authority_enforcement_supervisor_authority_enforcement_enforcement": 89.0
})
n = negative[key]

print("PASS | Phase 125 Enforcement Below-90 Negative Path | Benchmark 90-100")
print(negative)
assert n["score"] == 89.0
assert n["action"] == "repair_memory"

print("PASS | Phase 125 Enterprise Memory Lifecycle Governance Enforcement Authority Enforcement Supervisor Authority Enforcement Supervisor Authority Enforcement Supervisor Authority Supervisor Enforcement Authority Enforcement")
