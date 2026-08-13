from app.core.execution_feedback.execution_feedback_memory_lifecycle_governance_enforcement_authority_enforcement_supervisor_authority_enforcement_supervisor_authority_enforcement_supervisor import run


positive = run()
result = positive["memory_lifecycle_governance_enforcement_authority_enforcement_supervisor_authority_enforcement_supervisor_authority_enforcement_supervision"]

print("PASS | Phase 120 Supervisor Authority Enforcement Supervisor Contract | Benchmark 90-100")
print(positive)

assert result["score"] == 100.0
assert result["action"] == "enforce_memory_lifecycle_governance"


negative = run({"supervisor_authority_enforcement_supervisor_authority": 89.0})
negative_result = negative["memory_lifecycle_governance_enforcement_authority_enforcement_supervisor_authority_enforcement_supervisor_authority_enforcement_supervision"]

print("PASS | Phase 120 Supervisor Authority Enforcement Supervisor Below-90 Negative Path | Benchmark 90-100")
print(negative)

assert negative_result["score"] == 89.0
assert negative_result["action"] == "repair_memory"

print("PASS | Phase 120 Enterprise Memory Lifecycle Governance Enforcement Authority Enforcement Supervisor Authority Enforcement Supervisor Authority Enforcement Supervisor")
