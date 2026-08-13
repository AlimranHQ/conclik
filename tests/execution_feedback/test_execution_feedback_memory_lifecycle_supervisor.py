from app.core.execution_feedback.execution_feedback_memory_lifecycle_supervisor import (
    ExecutionFeedbackMemoryLifecycleSupervisor,
)

supervisor = ExecutionFeedbackMemoryLifecycleSupervisor()

components = {
    "governance": 100,
    "audit": 100,
    "integrity": 100,
    "verification": 100,
    "validation": 100,
    "certification": 100,
    "lifecycle": 100,
    "orchestration": 100,
    "controller": 100,
}

result = supervisor.supervise(components)

assert result["memory_lifecycle_supervision"]["score"] == 100
assert result["memory_lifecycle_supervision"]["signal"] == "supervision_approved"
assert result["memory_lifecycle_supervision"]["action"] == "continue_memory_lifecycle"

print("PASS | Phase 107 Memory Lifecycle Execution Supervisor Contract | Benchmark 90-100")
print(result)

negative_components = dict(components)
negative_components["governance"] = 89

negative = supervisor.supervise(negative_components)

assert negative["memory_lifecycle_supervision"]["score"] == 89
assert negative["memory_lifecycle_supervision"]["signal"] == "supervision_rejected"
assert negative["memory_lifecycle_supervision"]["action"] == "repair_memory"

print("PASS | Phase 107 Supervisor Below-90 Negative Path | Benchmark 90-100")
print(negative)
